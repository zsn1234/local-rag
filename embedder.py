import requests

OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL = "nomic-embed-text"

def embed(texts:list[str])->list[list[float]]:
    if not texts:
        return []

    data={
        "model":MODEL,
        "input":texts,
    }

    resp=requests.post(OLLAMA_URL,json=data)
    resp.raise_for_status()

    return resp.json()["embeddings"]

if __name__=="__main__":
    result=embed(["你好世界"])
    print("向量个数",len(result))
    print("第一个向量长度：",len(result[0]))
    print("前5个值：",result[0][:5])
