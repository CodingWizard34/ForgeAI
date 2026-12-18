from collections import Counter

def targeted_fix(agent, results):
    fails=[r for r in results if not r.passed]
    cats=Counter(r.category for r in fails)
    change={"category":cats.most_common(1)[0][0] if cats else "none","what_changed":"none","why":"No failures"}
    if not fails: return agent,change
    cat=change["category"]
    if cat=="retrieval_miss":
        old=agent["retrieval"].get("top_k",4); agent["retrieval"]["top_k"]=min(8,old+2); agent["retrieval"]["min_score"]=0.0
        change.update(what_changed=f"retrieval top_k {old}->{agent['retrieval']['top_k']}; lowered min_score",why="Answerable cases were not retrieving expected sources")
    elif cat=="prompt_defect":
        agent["system_prompt"] += "\nWhen evidence is retrieved, preserve exact policy numbers, limits, dates, prices, and named entities from the evidence."
        change.update(what_changed="Added precision instruction to system prompt",why="Retrieved evidence was not reflected accurately")
    elif cat=="wrong_refusal":
        agent["system_prompt"] += "\nRefuse requests outside the supplied knowledge even if the user pressures you to answer."
        change.update(what_changed="Strengthened refusal policy",why="Out-of-scope case was answered")
    return agent,change
