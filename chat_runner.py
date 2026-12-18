import argparse,yaml
from pathlib import Path
from forgeai.documents import load_documents,chunks
from forgeai.retrieval import Retriever
from forgeai.runner import answer
p=argparse.ArgumentParser(); p.add_argument("--agent",required=True); p.add_argument("--docs",default=None); a=p.parse_args()
agent=yaml.safe_load(Path(a.agent).read_text())
docs_dir=a.docs or str(Path(a.agent).parent/"docs")
docs=load_documents(docs_dir); retr=Retriever(chunks(docs,agent['retrieval']['chunk_size'],agent['retrieval']['overlap']),agent['retrieval']['top_k'])
print(f"Loaded {agent['name']}. Type 'exit' to quit.")
while True:
 q=input("> ").strip()
 if q.lower() in {"exit","quit"}: break
 r=answer(agent,retr,q); print(r['answer']); print("Sources:",", ".join(r['sources']) or "none")
