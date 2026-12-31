from pathlib import Path
import fitz
from docx import Document
import sys
sys.stdout.reconfigure(encoding="utf-8")

def load_txt(path:Path)->str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="gbk")

def load_docx(path)->str:
    doc=Document(path)
    paragraphs=[]
    for p in doc.paragraphs:
        paragraphs.append(p.text)
    return "\n".join(paragraphs)

def load_pdf(path)->str:
    doc=fitz.open(path)
    texts=[]
    for page in doc:
        texts.append(page.get_text())
    doc.close()
    return "\n".join(texts)

def load_file(path)->str:
    if path.suffix=='.txt':
        return load_txt(path)
    elif path.suffix=='.docx':
        return load_docx(path)
    elif path.suffix=='.pdf':
        return load_pdf(path)
    else:
        print(f"跳过不支持的格式：{path}")
        return ""

def load_directory(dir_path)->dict:
    dir_path=Path(dir_path)
    result={}
    for f in dir_path.iterdir():
        if f.is_file():
            try:
                result[f.name]=load_file(f)
            except Exception as e:
                print(f"解析失败{f.name}:{e}")
    return result

if __name__=="__main__":
    result=load_directory("docs")
    for filename,text in result.items():
        print("="*50)
        print(f"文件名：{filename}")
        print(f"内容（前100字）:{text[:100]}")
        print()
