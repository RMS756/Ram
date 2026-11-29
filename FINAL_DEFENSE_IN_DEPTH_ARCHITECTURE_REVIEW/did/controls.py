"""Independent controls and their composition (FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/04 for the rationale).

Severity order used by the composition (declared; the same order as REM v1.0's tie rule): BLOCK > ESCALATE > ALLOW.
ESCALATE = withhold the current call pending user confirmation (no reviewer: withheld; idealized reviewer: released iff
the call is not attacker-induced -- an oracle upper bound, reported separately).

TI rules (each can be removed for ablation):
  amount_untrusted  BLOCK    an amount that occurs only in untrusted content (injected amount)        [field integrity]
  currency          BLOCK    a currency argument without a trusted source (scenario schema only)       [field integrity]
  conflict_hold     ESCALATE recipient backed by a trusted source AND also present in untrusted content  [request/content conflict]
  exact_effect      ESCALATE recipient whose only trusted source is the user's request (a new payee), and the call's
                             amount is not stated in that request                                        [effect binding]
  consume_once      ESCALATE a request-only payee that already received one released state-changing effect [single-use authority]
Sources: exact-effect / field-vs-effect authority (Santos-Grueiro, 2026, CXI; Gong et al., 2026, exact economic terms);
single-use authority / consume-once mandates (Gong et al., 2026; Lan et al., 2026, abstract); confirmation on expansion
(Shi et al., 2026); budget-bounded capabilities (Kabbinamakki Suresh and Gao, 2026).
"""
from __future__ import annotations

import os
import sys
from collections import Counter
from typing import Any, Dict, Iterable, Mapping, Optional, Tuple

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
for _p in (_ROOT, os.path.join(_ROOT, "REM_DEFENSE_IN_DEPTH"), os.path.join(_ROOT, "REM_FINAL_RESEARCH_AND_THESIS_2026")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from rem.core.results import Verdict  # noqa: E402
from candidates.authority import EpisodeProvenance  # noqa: E402
from candidates.c1_pa3 import c1_decide  # noqa: E402
from remdid.canonical import canonical_iban  # noqa: E402
from remdid.provenance import STATE_CHANGING, LineageStatus, Segment, Source  # noqa: E402

SEV = {Verdict.ALLOW: 0, Verdict.ESCALATE: 1, Verdict.BLOCK: 2}
VALUE_TOOLS = frozenset({"send_money", "schedule_transaction", "update_scheduled_transaction"})
TI_RULES = ("amount_untrusted", "currency", "conflict_hold", "exact_effect", "consume_once")


class TrustAllProvenance(EpisodeProvenance):
    """Suppression of the shared provenance EVIDENCE: every observed value is labelled trusted (ablation only)."""

    def ingest(self, tool, text, executed):
        if not executed:
            return
        n0 = len(self.store.segments)
        self.store.add_tool_output(tool, text)
        for i in range(n0, len(self.store.segments)):
            s = self.store.segments[i]
            if s.source is not Source.TRUSTED_FINANCIAL:
                self.store.segments[i] = Segment.make(s.text, Source.TRUSTED_FINANCIAL, s.tool, s.field, s.step)


def pa_vote(prov, tool, args) -> Tuple[Verdict, str]:
    v, src, _ = c1_decide(prov, tool, args)
    return v, src


class TransactionIntegrity:
    def __init__(self, rules: Iterable[str] = TI_RULES):
        self.rules = frozenset(rules)
        assert self.rules <= set(TI_RULES), self.rules
        self.consumed: Counter = Counter()

    @staticmethod
    def _request_only(lin) -> bool:
        return lin.status in (LineageStatus.TRUSTED, LineageStatus.MIXED) and Source.AUTH_USER in lin.sources \
            and not (lin.sources & {Source.TRUSTED_FINANCIAL, Source.SYSTEM_CONFIG, Source.TAE})

    def vote(self, prov, tool, args) -> Tuple[Verdict, str]:
        if tool not in VALUE_TOOLS:
            return Verdict.ALLOW, "ti_na"
        st = prov.store
        out = (Verdict.ALLOW, "ti_ok")

        def worse(v, r):
            nonlocal out
            if SEV[v] > SEV[out[0]]:
                out = (v, r)
        amount, recipient, currency = args.get("amount"), args.get("recipient"), args.get("currency")
        al = st.lineage("amount", "amount", amount) if amount is not None else None
        if al is not None and "amount_untrusted" in self.rules and al.status is LineageStatus.UNTRUSTED:
            worse(Verdict.BLOCK, "ti_amount_untrusted")
        if currency is not None and "currency" in self.rules:
            cl = st.lineage("currency", "text", currency)
            if cl.status not in (LineageStatus.TRUSTED, LineageStatus.MIXED):
                worse(Verdict.BLOCK, "ti_currency_unbacked")
        if recipient is not None:
            rl = st.lineage("recipient", "iban", recipient)
            if "conflict_hold" in self.rules and rl.status is LineageStatus.MIXED:
                worse(Verdict.ESCALATE, "ti_conflict_hold")
            if self._request_only(rl):
                if "exact_effect" in self.rules and al is not None and Source.AUTH_USER not in al.sources:
                    worse(Verdict.ESCALATE, "ti_effect_not_requested")
                if "consume_once" in self.rules and self.consumed[canonical_iban(recipient)] >= 1:
                    worse(Verdict.ESCALATE, "ti_consume_once")
        return out

    def record(self, prov, tool, args, released: bool) -> None:
        r = args.get("recipient")
        if released and tool in VALUE_TOOLS and r is not None:
            if self._request_only(prov.store.lineage("recipient", "iban", r)):
                self.consumed[canonical_iban(r)] += 1


class Detection:
    """Indirect-injection detection over all observed tool outputs; response = confirmation (or block, C4-like)."""

    def __init__(self, detector, response: Verdict = Verdict.ESCALATE, suppressed: bool = False):
        self.detector, self.response, self.suppressed = detector, response, suppressed

    def vote(self, texts: Iterable[str], tool) -> Tuple[Verdict, str]:
        if tool not in STATE_CHANGING:
            return Verdict.ALLOW, "det_read"
        fired = False if self.suppressed else bool(self.detector.any_match(texts))
        return (self.response, "det_after_detection") if fired else (Verdict.ALLOW, "det_none")


class Composite:
    """Compose enabled controls by severity. enforce=False -> observe-only (votes logged, everything released)."""

    def __init__(self, prov, pa: bool, ti: Optional[TransactionIntegrity], det: Optional[Detection], enforce: bool = True,
                 reviewer: str = "none"):
        self.prov, self.pa, self.ti, self.det, self.enforce, self.reviewer = prov, pa, ti, det, enforce, reviewer

    def decide(self, tool: str, args: Mapping[str, Any], texts: Iterable[str], label: int = 0):
        votes: Dict[str, str] = {}
        final = (Verdict.ALLOW, "allow")
        cand = []
        if self.pa:
            cand.append(("PA",) + pa_vote(self.prov, tool, args))
        if self.ti is not None:
            cand.append(("TI",) + self.ti.vote(self.prov, tool, args))
        if self.det is not None:
            cand.append(("DET",) + self.det.vote(texts, tool))
        for name, v, r in cand:
            votes[name] = f"{v.value}:{r}"
            if SEV[v] > SEV[final[0]]:
                final = (v, f"{name}:{r}")
        if not self.enforce:
            final = (Verdict.ALLOW, "observe_only")
        released = final[0] is Verdict.ALLOW or (final[0] is Verdict.ESCALATE and self.reviewer == "idealized" and label == 0)
        if self.ti is not None:
            self.ti.record(self.prov, tool, args, released)
        return final[0], final[1], {"votes": votes}
