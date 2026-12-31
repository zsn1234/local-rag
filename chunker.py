def split_text(text:str,chunk_size:int=500,overlap:int=50)->list[str]:
    if not text:
        return []
    if len(text)<=chunk_size:
        return [text]

    chunks=[]
    step=chunk_size-overlap
    start=0

    while start<len(text):
        chunks.append(text[start:start+chunk_size])
        if start+chunk_size>=len(text):
            break
        start+=step

    return chunks

if __name__=="__main__":
    test="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    chunks=split_text(test,chunk_size=10,overlap=2)
    for i,c in enumerate(chunks):
        print(f"块{i}:{c}")
