# 🧠 Local PDF Q&A (RAG Application)

A full-stack, offline-first Retrieval-Augmented Generation (RAG) application. This project extracts text from PDF documents, stores them in a local vector database, and uses a local Large Language Model (LLM) to intelligently answer questions about the document.

Designed with **Multi-Tenancy** built-in: Every user session generates a unique cryptographic UUID, ensuring that document contexts and knowledge bases are mathematically isolated across different users.

## 🚀 Tech Stack

**Backend (Python)**
* **Web Framework:** FastAPI (Asynchronous API endpoints)
* **Vector Database:** ChromaDB 
* **Embeddings:** HuggingFace `SentenceTransformers` (`all-MiniLM-L6-v2`) via Chroma Local.
* **Document Parsing:** PyMuPDF (`fitz`) for fast text extraction.
* **LLM Engine:** LM Studio (Intercepted via the official `openai` Python SDK).

**Frontend (JavaScript)**
* **Framework:** Vue 3 (Composition API)
* **Build Tool:** Vite
* **Styling:** Tailwind CSS (v3)

## 🏗️ Architecture Features
* **Intelligent Chunking:** Automatically slices large PDFs into overlapping strings (Chunk Size: 1000, Overlap: 200) to preserve context boundaries.
* **Offline Privacy:** 100% of the embedding calculations and LLM inferences occur entirely on the local CPU/GPU. No internet connection to OpenAI is required.
* **Data Isolation:** Implements session-based UUIDv4 namespaces across the frontend and backend to isolate vector queries per user.

---

## 💻 How to Run Locally

### 1. The Inference Server (LM Studio)
1. Download and open [LM Studio](https://lmstudio.ai/).
2. Download any lightweight LLM (e.g., Llama-3 8B or Mistral).
3. Navigate to the **Local Server** tab (`<->` icon).
4. Start the server on `http://localhost:1234`.

### 2. The Vector API (Backend)
Open a terminal and navigate to the `backend/` directory:
```bash
# 1. Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\activate   # (Windows)
# source venv/bin/activate # (Mac/Linux)

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the FastAPI server
uvicorn main:app --reload
```
*API Documentation will be available at `http://localhost:8000/docs`*

### 3. The UI (Frontend)
Open a **second terminal** and navigate to the `frontend/` directory:
```bash
# 1. Install dependencies
npm install

# 2. Start the Vue development server
npm run dev
```
*The web interface will be available at `http://localhost:5173`*

---
*Built from scratch for learning modern AI engineering.*
