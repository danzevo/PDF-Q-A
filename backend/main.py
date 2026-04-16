from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os

from services.document_processor import extract_text_from_pdf, chunk_text
from database.chroma_db import insert_chunks, delete_namespace
from services.qa_service import answer_question

app = FastAPI(title="Local PDF AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...), namespace: str = Form(...)):
    """
    Receives a PDF from the frontend, processes it, and saves it to the database
    """
    # 1. Save the uploaded file temporarily to our disk
    temp_path = f"temp_{file.filename}" 
    with open(temp_path, "wb") as buffer: 
        shutil.copyfileobj(file.file, buffer)

    try:
        # 2. Extract, Chunk, and Save! (Your code does the heavy lifting)
        text = extract_text_from_pdf(temp_path)
        chunks = chunk_text(text)

        insert_chunks("my_pdf_collection", chunks, namespace)

        # 3. Clean up the temporary file so we don't waste hard drive space
        os.remove(temp_path)

        return {"message": f"Successfully processed {len(chunks)} chunks from {file.filename}!"}
    except Exception as e:
        return {"error": str(e)}

@app.post("/ask")
async def ask_question(question: str = Form(...), namespace: str = Form(...)):
    """
    Receives a question, routes it through our RAG chain, and returns the response
    """
    try:
        answer = answer_question(question, namespace)
        return {"answer": answer}
    except Exception as e:
        return {"error": str(e)}

@app.delete("/wipe")
async def wipe_memory(namespace: str = Form(...)):
    """Deletes all database chunks for a given user namespace"""
    try:
        delete_namespace("my_pdf_collection", namespace)
        
        return {"message": f"Successfully wiped all memory for user {namespace}."}
    except Exception as e:
        return {"error": str(e)}