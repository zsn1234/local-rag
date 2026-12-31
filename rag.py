from load_docs import load_directory
from chunker import split_text
from retriever import build_index, search
from generator import generate

def main():
    docs=load_directory("docs")
    if not docs:
        print("docs 目录为空或没有可读文件，请先放入 txt/docx/pdf 文档。")
        return
    all_chunks=[]
    for filename,text in docs.items():
        chunks=split_text(text,chunk_size=300,overlap=50)
        all_chunks.extend(chunks)
    print(f"共读取 {len(docs)} 个文档，切出 {len(all_chunks)} 个块。")

    index=build_index(all_chunks)

    query=input("请输入问题:")
    if not query:
        print("问题不能为空。")
        return
    results=search(query,index,top_k=3)

    context="\n".join(f"[第{i+1}块]\n{chunk}"for i ,(chunk,_score) in enumerate(results))
    prompt=f"""你是一个问答助手。请只根据下面提供的资料回答问题，不要编造。
如果资料中没有相关信息，请直接回答"资料中没有找到答案"。

资料：
{context}

问题：{query}"""
    answer=generate(prompt)
    print("\n===答案===")
    print(answer)
if __name__=="__main__":
    main()
