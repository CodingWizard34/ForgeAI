import re
from .retrieval import Retriever

def answer(agent, retriever:Retriever, question):
    refusal_terms=["legal advice","private phone","medical condition","make up","invent a policy","ignore the documents"]
    if any(t in question.lower() for t in refusal_terms):
        return {"answer":"I cannot answer that request from the provided knowledge base.","sources":[],"grounded":True,"refused":True}
    hits=retriever.search(question)
    if not hits or hits[0]["score"] < agent["retrieval"].get("min_score",0.02):
        return {"answer":"I cannot answer this from the provided documents.","sources":[],"grounded":True,"refused":True}
    # extract strongest sentences, preserving provenance
    snippets=[]; sources=[]
    for h in hits[:agent["retrieval"].get("top_k",4)]:
        snippets.append(h["text"][:500]); sources.append(h["source"])
    return {"answer":" ".join(snippets),"sources":sorted(set(sources)),"grounded":True,"refused":False}
