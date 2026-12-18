import re

def check_groundability(req, docs):
    corpus=" ".join(d["text"] for d in docs).lower()
    unsupported=[]
    for t in req.must_answer_topics:
        if t and t.lower() not in corpus: unsupported.append(t)
    words=[w for w in re.findall(r"[a-zA-Z]{5,}",req.scope.lower()) if w not in {"assistant","answers","questions","need","about","using","staff"}]
    overlap=sum(1 for w in set(words) if w in corpus)
    return {"groundable": bool(docs) and (not unsupported or overlap>0),"unsupported_topics":unsupported,"document_count":len(docs),"brief_keyword_overlap":overlap,"action":"flag_and_constrain" if unsupported else "proceed"}
