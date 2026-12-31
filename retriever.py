import numpy as np
from embedder import embed
from typing import List,Tuple
import math

def build_index(chunks:List[str])->List[Tuple[str,List[float]]]:
    chunk_vecs=embed(chunks)
    return list(zip(chunks,chunk_vecs))

def cosine_similarity(a,b)->float:
    a=np.array(a,dtype=float)
    b=np.array(b,dtype=float)

    dot=np.dot(a,b)
    norm_a=np.linalg.norm(a)
    norm_b=np.linalg.norm(b)

    if norm_a==0 or norm_b==0:
        return 0.0
    return float(dot/(norm_a*norm_b))

def search(query:str,index:List[Tuple[str,List[float]]],top_k:int=3)->list[tuple[str,float]]:
    if not index:
        return []
    query_vec=embed([query])[0]
    scored=[]
    for chunk,vec in index:
        score=cosine_similarity(query_vec,vec)
        scored.append((score,chunk))

    scored.sort(key=lambda x:x[0],reverse=True)
    top=scored[:top_k]

    return [(chunk,score) for score,chunk in top]
if __name__=="__main__":
    chunks=[
        "苹果是一种常见的水果，富含维生素。",
        "Python 是一门流行的编程语言。",
        "北京是中国的首都。",
        "足球是世界上最受欢迎的运动。",
    ]
    index=build_index(chunks)
    results=search("哪座城市是中国的首都？",index)
    for chunk,score in results:
        print(f"{score:.4f} {chunk}")
