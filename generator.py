import requests

MODEL="qwen2.5:7b"
URL="http://localhost:11434/api/generate"

def generate(prompt:str)->str:
    payload={
        "model":MODEL,
        "prompt":prompt,
        "stream":False
    }
    resp=requests.post(URL,json=payload)
    resp.raise_for_status()
    return resp.json()["response"]

if __name__=="__main__":
    print(generate("用一句话介绍你自己"))
