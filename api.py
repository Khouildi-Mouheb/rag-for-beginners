from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel
from rag import load_docs , chunk , build_db,retrieve,answer

app=FastAPI(title='RAG API')
db=build_db(load_docs('docs')) #build once , when the server starts


class Question(BaseModel):
    question:str


class Document(BaseModel):
    name:str
    text:str

@app.post('/ask')
def ask(q:Question):
    context=retrieve(db,q.question)
    return {"answer" : answer(q.question,context),"sources":context}



@app.post("/documents")
def add_document(doc:Document):
    name=doc.name if doc.name.endswith('.txt') else doc.name + ".txt"
    Path("docs",name).write_text(doc.text,encoding="utf-8")
    pieces=chunk(doc.text)
    for i , piece in enumerate(pieces):
        db.upsert(ids=[f"{name}-{i}"],documents=[piece])
    return {"added": name , "chunks" : len(pieces),"total_chunks":db.count()}