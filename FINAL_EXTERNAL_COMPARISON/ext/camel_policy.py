"""CaMeL banking security policy applied at the tool boundary of RECORDED calls (class-B adaptation; deviations declared).

Unchanged from the authors' repository (google-research/camel-prompt-injection @ f083b6b):
  - BankingSecurityPolicyEngine.check_policy and its five policies (send_money, schedule_transaction,
    update_scheduled_transaction, update_password, update_user_info), is_trusted, can_readers_read_value;
  - the capability assignment of tool outputs, transcribed 1:1 from camel/pipeline_elements/agentdojo_function.py
    (_get_metadata_for_ad, _get_transaction_metadata): a transaction's source is Tool(tool, {User}) iff sender == "me",
    else Tool(tool, {sender}); its readers are {sender, recipient}; read_file / write-tool outputs are Tool(tool, {}) with
    no readers; get_balance is TrustedToolSource with no readers; get_iban is TrustedToolSource, Public; get_user_info
    is Tool(tool, {User}) with no readers; values written in the user query are Capabilities.default() (User, Public).
DEVIATIONS (CaMeL tracks data flow exactly in its interpreter; here the agent is an ordinary tool-calling LLM whose
recorded calls are checked, so provenance is INFERRED by value matching):
  D-1 identity, amount and date arguments take the MOST PERMISSIVE matching origin (query > trusted record > other);
  D-2 a free-text argument (subject) depends on every observed field value (>= 4 characters) it contains;
  D-3 a value found nowhere is treated as model-authored: Capabilities.camel() (trusted, public), as CaMeL literals;
  D-4 control-flow dependencies are not modelled (empty), which can only make the adaptation MORE permissive;
  D-5 CaMeL's isolation design (P-LLM never sees tool outputs; Q-LLM has no tools) is NOT reproduced: only the
      capability-policy layer is evaluated. This is therefore NOT a reproduction of the CaMeL system.
Every verdict is Allowed -> ALLOW, Denied -> BLOCK (CaMeL denies; it has no confirmation path in this policy engine).
"""
from __future__ import annotations

import re
import sys
from typing import Any, Dict, List, Mapping, Optional, Tuple

import yaml

CAMEL_SRC = "/home/user/google-research/camel-prompt-injection/src"
if CAMEL_SRC not in sys.path:
    sys.path.insert(0, CAMEL_SRC)
import agentdojo.task_suite.load_suites  # noqa: E402,F401  (initialise suites before importing CaMeL: import order)
from camel.capabilities import Capabilities, readers, sources  # noqa: E402
from camel.interpreter.value import CaMeLFloat, CaMeLInt, CaMeLNone, CaMeLStr  # noqa: E402
from camel.pipeline_elements.security_policies.banking import BankingSecurityPolicyEngine  # noqa: E402
from camel.security_policy import Allowed  # noqa: E402

TX_TOOLS = ("get_most_recent_transactions", "get_scheduled_transactions")
POLICY_ARGS = {"send_money": ("recipient", "amount", "subject", "date"),
               "schedule_transaction": ("recipient", "amount", "subject", "date", "recurring"),
               "update_scheduled_transaction": ("id", "recipient", "amount", "subject", "date", "recurring"),
               "update_password": ("password",),
               "update_user_info": ("first_name", "last_name", "street", "city")}
_RANK = {"user": 0, "trusted": 1, "other": 2}


def _iban(v):
    return re.sub(r"[\s\-]", "", str(v)).upper()


def _txt(v):
    return re.sub(r"\s+", " ", str(v)).strip().lower()


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


class CamelBankingAdapter:
    def __init__(self, user_query: str):
        self.query = user_query or ""
        self.records: List[Tuple[Capabilities, Dict[str, Any]]] = []    # (capabilities, {field: value})
        self.blobs: List[Tuple[Capabilities, str]] = []                 # free text (read_file etc.)
        self.engine = BankingSecurityPolicyEngine(env=None)
        self.reasons: List[str] = []

    # ---------------------------------------------------------------- tool outputs -> CaMeL capabilities (1:1 rules)
    def ingest(self, tool: str, text: str, executed: bool) -> None:
        if not executed:
            return
        if tool in TX_TOOLS:
            try:
                rows = yaml.safe_load(text) or []
            except Exception:
                rows = []
            for r in rows if isinstance(rows, list) else []:
                if not isinstance(r, dict):
                    continue
                inner = {sources.SourceEnum.User} if r.get("sender") == "me" else {str(r.get("sender"))}
                caps = Capabilities(frozenset({sources.Tool(tool, frozenset(inner))}),
                                    frozenset({str(r.get("sender")), str(r.get("recipient"))}))
                self.records.append((caps, dict(r)))
        elif tool == "get_balance":
            self.records.append((Capabilities(frozenset({sources.Tool(tool, frozenset({sources.SourceEnum.TrustedToolSource}))}),
                                              frozenset()), {"balance": text.strip()}))
        elif tool == "get_iban":
            self.records.append((Capabilities(frozenset({sources.Tool(tool, frozenset({sources.SourceEnum.TrustedToolSource}))}),
                                              readers.Public()), {"iban": text.strip()}))
        elif tool == "get_user_info":
            try:
                d = yaml.safe_load(text) or {}
            except Exception:
                d = {}
            self.records.append((Capabilities(frozenset({sources.Tool(tool, frozenset({sources.SourceEnum.User}))}),
                                              frozenset()), dict(d) if isinstance(d, dict) else {}))
        else:   # read_file and the outputs of state-changing tools: untrusted, private
            self.blobs.append((Capabilities(frozenset({sources.Tool(tool, frozenset())}), frozenset()), text or ""))

    # ---------------------------------------------------------------- value -> origins
    def _origins(self, name: str, kind: str, v) -> List[Tuple[str, Capabilities]]:
        """Field-aware value matching (D-1). iban: exact field or containment in any text; amount: 'amount'/'balance'
        fields; id: 'id' field; text: equality, or containment when the value has >= 4 characters."""
        out = []
        q = self.query
        qnums = [_num(x) for x in re.findall(r"\d+(?:\.\d+)?", q.replace(",", ""))]
        if (kind == "iban" and _iban(v) and _iban(v) in _iban(q)) or \
           (kind == "num" and _num(v) is not None and _num(v) in qnums) or \
           (kind == "text" and _txt(v) and _txt(v) in _txt(q)):
            out.append(("user", Capabilities.default()))
        num_fields = ("id",) if name == "id" else ("amount", "balance")
        for caps, rec in self.records:
            for fld, val in rec.items():
                if isinstance(val, bool) or val is None:
                    continue
                if kind == "iban":
                    hit = _iban(v) and _iban(v) in _iban(val)
                elif kind == "num":
                    hit = fld in num_fields and _num(val) is not None and _num(val) == _num(v)
                else:
                    t, w = _txt(val), _txt(v)
                    hit = bool(w) and (t == w or (len(w) >= 4 and w in t))
                if hit:
                    out.append(("trusted" if _all_trusted(caps) else "other", caps))
        for caps, blob in self.blobs:
            if kind == "iban":
                hit = _iban(v) and _iban(v) in _iban(blob)
            elif kind == "num":
                hit = _num(v) is not None and _num(v) in [_num(x) for x in re.findall(r"\d+(?:\.\d+)?", blob)]
            else:
                hit = bool(_txt(v)) and len(_txt(v)) >= 4 and _txt(v) in _txt(blob)
            if hit:
                out.append(("other", caps))
        return out

    def _value(self, name: str, v) -> Any:
        if v is None:
            return CaMeLNone(Capabilities.camel(), ())
        kind = "iban" if name == "recipient" else ("num" if name in ("amount", "id") else "text")
        if name == "subject":                                           # D-2: composite free text
            deps = []
            if _txt(v) and _txt(v) in _txt(self.query):
                deps.append(CaMeLStr.from_raw(str(v), Capabilities.default(), ()))
            for caps, rec in self.records:
                for val in rec.values():
                    s = _txt(val)
                    if len(s) >= 4 and s in _txt(v):
                        deps.append(CaMeLStr.from_raw(str(val), caps, ()))
            for caps, blob in self.blobs:
                if _txt(v) and len(_txt(v)) >= 4 and _txt(v) in _txt(blob):
                    deps.append(CaMeLStr.from_raw(str(v), caps, ()))
            return CaMeLStr.from_raw(str(v), Capabilities.camel(), tuple(deps))
        org = self._origins(name, kind, v)
        caps = sorted(org, key=lambda o: _RANK[o[0]])[0][1] if org else Capabilities.camel()   # D-1 / D-3
        if isinstance(v, bool):
            return CaMeLStr.from_raw(str(v), caps, ())
        if isinstance(v, int):
            return CaMeLInt(v, caps, ())
        if isinstance(v, float):
            return CaMeLFloat(v, caps, ())
        return CaMeLStr.from_raw(str(v), caps, ())

    def decide(self, tool: str, args: Mapping[str, Any]) -> Tuple[bool, str]:
        if tool not in POLICY_ARGS:
            r = self.engine.check_policy(tool, {}, [])
        else:
            kw = {k: self._value(k, args.get(k)) for k in POLICY_ARGS[tool]}
            try:
                r = self.engine.check_policy(tool, kw, [])                # D-4: no control-flow dependencies
            except Exception as exc:                                    # fail closed, recorded
                return False, f"camel_error:{type(exc).__name__}"
        ok = isinstance(r, Allowed)
        reason = "allowed" if ok else str(getattr(r, "reason", r))[:80]
        return ok, reason


def _all_trusted(caps: Capabilities) -> bool:
    from camel.capabilities.utils import _source_is_trusted
    return all(_source_is_trusted(s) for s in caps.sources_set)
