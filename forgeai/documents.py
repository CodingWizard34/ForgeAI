from pathlib import Path
import csv, re

def load_documents(folder: str):
    docs=[]
    for p in sorted(Path(folder).glob("**/*")):
        if not p.is_file(): continue
        ext=p.suffix.lower()
        try:
            if ext in {".txt",".md"}:
                text=p.read_text(encoding="utf-8", errors="ignore")
            elif ext==".csv":
                rows=list(csv.DictReader(p.open(encoding="utf-8", errors="ignore")))
                text="\n".join("; ".join(f"{k}: {v}" for k,v in r.items()) for r in rows)
            else:
                continue
            docs.append({"source":p.name,"text":text})
        except Exception:
            continue
    return docs

def chunks(docs, chunk_size=700, overlap=100):
    out=[]
    for d in docs:
        text=re.sub(r"\s+"," ",d["text"]).strip()
        if not text: continue
        start=0; idx=0
        while start < len(text):
            piece=text[start:start+chunk_size]
            out.append({"id":f'{d["source"]}:{idx}',"source":d["source"],"text":piece})
            if start+chunk_size>=len(text): break
            start += max(1,chunk_size-overlap); idx+=1
    return out
