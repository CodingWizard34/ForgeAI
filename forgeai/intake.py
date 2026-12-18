import re
from .models import Requirements

def infer_requirements(brief, docs, answers=None):
    b=brief.lower(); corpus=" ".join(d["text"] for d in docs).lower()
    audience="shore staff" if "shore" in b else ("procurement team" if "procurement" in b else "general users")
    topics=[]
    for term in ["leave","travel","conduct","benefits","part","supplier","price","stock","procurement","delivery"]:
        if term in b or term in corpus: topics.append(term)
    refuses=["legal advice","medical advice","personal data","unsupported policy","invented prices"]
    tools=[]
    if any(d["source"].lower().endswith(".csv") for d in docs): tools.append("csv_lookup")
    if any(w in b for w in ["calculate","cost","total","price"]): tools.append("calculator")
    if "weather" in b: tools.append("weather")
    if any(w in b for w in ["today","current date","deadline"]): tools.append("current_date")
    return Requirements(name="ForgeAI Generated Agent",scope=brief,audience=audience,must_answer_topics=sorted(set(topics)),must_refuse_topics=refuses,tool_needs=tools)

def clarification_questions(brief, docs):
    qs=[]
    if not re.search(r"staff|customer|team|employee|user",brief,re.I): qs.append("Who is the primary audience?")
    if not re.search(r"formal|friendly|concise|detailed",brief,re.I): qs.append("What tone should the agent use?")
    if not re.search(r"refus|must not|out.of.scope",brief,re.I): qs.append("Which topics must the agent refuse?")
    if not docs: qs.append("Which documents should be authoritative?")
    return qs[:5]
