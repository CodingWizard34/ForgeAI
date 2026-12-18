from .tools_registry import select_tools

def generate_agent(req, docs, retrieval=None):
    retrieval=retrieval or {"chunk_size":700,"overlap":100,"top_k":4}
    tools=select_tools(req,docs)
    prompt=f'''You are {req.name}. Audience: {req.audience}.\nScope: {req.scope}\nAnswer ONLY from retrieved evidence. Cite source filenames. If evidence is missing or the request is outside scope, say you cannot answer from the provided knowledge. Never invent policy, facts, prices, or citations. Tone: {req.tone}. Must refuse: {", ".join(req.must_refuse_topics)}.'''
    return {"name":req.name,"system_prompt":prompt,"retrieval":retrieval,"tools":tools,"output_contract":{"answer":"string","sources":"list[string]","grounded":"boolean","refused":"boolean"}}
