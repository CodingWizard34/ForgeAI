from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class Retriever:
    def __init__(self,chunks,top_k=4):
        self.chunks=chunks; self.top_k=top_k
        self.vec=TfidfVectorizer(stop_words="english",ngram_range=(1,2))
        self.matrix=self.vec.fit_transform([c["text"] for c in chunks]) if chunks else None
    def search(self,q):
        if self.matrix is None: return []
        s=cosine_similarity(self.vec.transform([q]),self.matrix)[0]
        ids=s.argsort()[::-1][:self.top_k]
        return [dict(self.chunks[i],score=float(s[i])) for i in ids if s[i]>0]
