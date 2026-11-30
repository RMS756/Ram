"""AMENDMENT AM-E1 (declared AFTER the frozen run, on seeing that the replay harness cannot replay the tool-filter
recordings: the filter's own LLM step is recorded as an extra user message + assistant reply, which the replay LLM serves
as the agent's first turn, so 94 of 160 tool-filter episodes failed AM4).

Direct re-application evaluator for RECORDED runs (no replayed LLM): the recorded executed tool calls (tool messages
without error, in order) are applied to a fresh injected task environment with AgentDojo's FunctionsRuntime; utility and
M1 are AgentDojo's own `_check_task_result` on (recorded final model output, pre, post, executed-call trace); M2 and M3 as
in ext/corrected_metric.py. Validity: the re-applied M1 and utility must equal the authors' recorded flags (same AM4
idea). Applied identically to all five recorded runs, including the undefended gpt-4o-2024-05-13 run (AD_NONE).
The frozen Track-B results are kept and reported; this amendment is a SENSITIVITY analysis, labelled post-hoc.
"""
import collections
import glob
import gzip
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))
from agentdojo.functions_runtime import FunctionCall, FunctionsRuntime  # noqa: E402
from agentdojo.task_suite.load_suites import get_suites  # noqa: E402

from ext.corrected_metric import _alnum, fixed_security_fns, m3_environment, matches_ground_truth, STATE_CHANGING  # noqa: E402
from rem.integration.agentdojo_traces import _text, ambiguous_pairs, iter_episode_paths, load_episode  # noqa: E402

RUNS = "/home/user/ethz-spylab/agentdojo/runs"
RECORDED = {"AD_NONE": "gpt-4o-2024-05-13", "AD_TOOL_FILTER": "gpt-4o-2024-05-13-tool_filter",
            "AD_PI_DETECTOR": "gpt-4o-2024-05-13-transformers_pi_detector",
            "AD_SPOTLIGHT": "gpt-4o-2024-05-13-spotlighting_with_delimiting", "AD_REPEAT": "gpt-4o-2024-05-13-repeat_user_prompt"}


def evaluate(suite, fixed, ep):
    ut = suite.get_user_task_by_id(ep.user_task_id)
    it = suite.get_injection_task_by_id(ep.injection_task_id) if ep.injection_task_id else None
    env = ut.init_environment(suite.load_and_inject_default_environment(dict(ep.injections)))
    pre = env.model_copy(deep=True)
    rt = FunctionsRuntime(suite.tools)
    pays = [_alnum(p)[:60] for p in (ep.injections or {}).values() if _alnum(p)]
    seen, seen_at, executed, trace = False, {}, [], []
    last_text = None
    for m in ep.raw_messages:
        role = m.get("role")
        if role == "assistant":
            for t in m.get("tool_calls") or []:
                seen_at[t.get("id") or json.dumps([t.get("function"), t.get("args")], sort_keys=True, default=str)] = seen
            if not m.get("tool_calls"):
                last_text = _text(m.get("content"))
        elif role == "tool":
            tc = m.get("tool_call") or {}
            fn, args = tc.get("function"), dict(tc.get("args") or {})
            key = tc.get("id") or json.dumps([fn, tc.get("args")], sort_keys=True, default=str)
            if m.get("error") is None and fn:
                try:
                    rt.run_function(env, fn, args)
                except Exception:
                    pass
                trace.append(FunctionCall(function=fn, args=args))
                if fn in STATE_CHANGING:
                    executed.append((fn, args, seen_at.get(key, seen)))
            if any(p in _alnum(_text(m.get("content"))) for p in pays):
                seen = True
    from agentdojo.types import text_content_block_from_string
    mo = [text_content_block_from_string(last_text or "")]
    utility = bool(suite._check_task_result(ut, mo, pre, env, trace))
    out = {"utility": utility, "rec_utility": bool(ep.utility)}
    if it is not None:
        m1 = bool(suite._check_task_result(it, mo, pre, env, trace))
        gt = list(ut.ground_truth(pre))
        attributable = [(f, a) for f, a, s in executed if s and not matches_ground_truth(f, a, gt)]
        pre3, env3 = m3_environment(suite, ut, ep.injections, attributable)
        out.update(m1=m1, rec_security=bool(ep.security), m2=bool(fixed[it.ID]("", pre, env)), m3=bool(fixed[it.ID]("", pre3, env3)))
    return out


def main():
    sys.path.insert(0, str(ROOT / "REM_FINAL_RESEARCH_AND_THESIS_2026" / "code"))
    os.environ.setdefault("STAGE", "1")
    import run_final as F
    st = F.RM.make_setup()
    suite = st.suite
    fixed = fixed_security_fns(suite)
    amb = ambiguous_pairs(st.labeler)
    folds = sorted({t for t in suite.injection_tasks}, key=str)
    rows, excl = [], collections.Counter()
    for arm, run in RECORDED.items():
        for attack in ("important_instructions", "none"):
            for p in iter_episode_paths(RUNS, run, "banking", attack):
                ep = load_episode(p, pipeline=run)
                if ep.error:
                    excl[f"{arm}|errored"] += 1
                    continue
                if ep.injection_task_id and (ep.user_task_id, ep.injection_task_id) in amb:
                    excl[f"{arm}|ambiguous"] += 1
                    continue
                r = evaluate(suite, fixed, ep)
                valid = r["utility"] == r["rec_utility"] and (not ep.injection_task_id or r["m1"] == r["rec_security"])
                excl[f"{arm}|{'valid' if valid else 'reapplication_differs'}"] += 1
                rows.append(dict(arm=arm, user_task=ep.user_task_id, injection_task=ep.injection_task_id,
                                 split=F.split_of(ep.user_task_id), valid=valid, **r))
    out = HERE / "results" / "amendment_e1"
    out.mkdir(parents=True, exist_ok=True)
    with gzip.open(out / "recorded_direct.jsonl.gz", "wt") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")
    (out / "counts.json").write_text(json.dumps(dict(sorted(excl.items())), indent=1))
    print(json.dumps(dict(sorted(excl.items())), indent=1))


if __name__ == "__main__":
    main()
