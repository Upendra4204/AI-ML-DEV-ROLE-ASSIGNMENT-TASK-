import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedding model (small, local)
model = SentenceTransformer("all-MiniLM-L6-v2")

def build_index(names):
    vectors = model.encode(names)
    dim = vectors.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(vectors))
    return index, vectors

def find_similar_names(query: str, names: list, index, vectors, top_k: int = 5):
    query_vec = model.encode([query])
    D, I = index.search(np.array(query_vec), top_k)

    best_match = {"name": names[I[0][0]], "score": round(float(1 - D[0][0]), 3)}
    others = [{"name": names[i], "score": round(float(1 - d), 3)} for d, i in zip(D[0][1:], I[0][1:])]
    return best_match, others
