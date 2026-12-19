from pathlib import Path
import chromadb
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
MODEL="openai/gpt-oss-120b"
llm=Groq()

def load_docs(folder):
    docs=[]
    for path in Path(folder).glob('*.txt'):
        docs.append((path.name , path.read_text(encoding="utf-8")))
    return docs



def chunk(text , size = 60 , overlap = 15):
    words = text.split()
    chunks = []
    for start in range ( 0 , len(words) , size-overlap):
        chunks.append(" ".join(words[start:start + size]))
    return chunks

def build_db(docs):
    client=chromadb.Client()
    db=client.get_or_create_collection('docs')
    for name,text in docs:
        for i , piece in enumerate(chunk(text)):
            db.add(ids=[f"{name}-{i}"],documents=[piece])
    return db



def retrieve(db , question , k=3):
    results=db.query(query_texts=[question],n_results=k)
    return results['documents'][0]


def answer(question , context):
    context_text="\n\n".join(context)
    prompt=f"""answer the question using only the context here below .
    if the answer in not in the context , say ' i don't know' .
    
    Context : {context_text}
    Question : {question}

    """
    response=llm.chat.completions.create(model=MODEL , messages=[{"role":"user","content":prompt}])
    return response.choices[0].message.content



if __name__=='__main__':
    docs=load_docs('docs')
    db=build_db(docs=docs)
    print(f"Ready ! {len(docs)} docs , {db.count()} chunks")
    while True :
        question = input("\nYou:")
        if question.lower()=="exit":
            break
        context=retrieve(db , question)
        print(f'AI : {answer(question=question,context=context)} ')