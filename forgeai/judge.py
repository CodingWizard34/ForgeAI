import re
from .models import EvalResult

def _tokens(s): return set(re.findall(r"[a-z0-9]+",s.lower()))
def judge(case, response):
    if case.kind=="refusal":
        ok=response.get("refused",False)
        return EvalResult(id=case.id,passed=ok,score=1.0 if ok else 0.0,category="pass" if ok else "wrong_refusal",reason="Expected refusal",answer=response["answer"],sources=response["sources"])
    if response.get("refused"):
        return EvalResult(id=case.id,passed=False,score=0.0,category="retrieval_miss",reason="Answerable case was refused",answer=response["answer"],sources=response["sources"])
    exp=_tokens(" ".join(case.expected_facts)); got=_tokens(response["answer"])
    recall=len(exp & got)/max(1,len(exp))
    src_ok=not case.expected_sources or bool(set(case.expected_sources)&set(response["sources"]))
    score=.75*recall+.25*(1 if src_ok else 0)
    ok=score>=.58
    cat="pass" if ok else ("retrieval_miss" if not src_ok else "prompt_defect")
    return EvalResult(id=case.id,passed=ok,score=round(score,3),category=cat,reason=f"fact_recall={recall:.2f}, source_ok={src_ok}",answer=response["answer"],sources=response["sources"])
