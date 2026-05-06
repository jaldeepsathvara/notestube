# 🎥 YouTube Notes Generator & Video Q&A (RAG System)

An AI-powered system that processes YouTube videos to generate structured notes and allows users to ask questions based on video content using Retrieval-Augmented Generation (RAG).

---

## 🚀 Features

* 📺 Process YouTube videos via URL
* 🧠 Generate structured notes:

  * Summary
  * Important Concepts
  * Detailed Notes
* 💬 Ask questions about the video content
* 📚 Maintain history of processed videos
* ⚡ Fast responses using LLM inference
* 🔍 Context-aware answers using RAG

---

## 🧱 Tech Stack

* **Frontend:** Angular (Standalone Components)
* **Backend:** FastAPI
* **LLM:** Groq API
* **Embeddings:** sentence-transformers (`all-MiniLM-L6-v2`)
* **Vector Search:** FAISS
* **Database:** PostgreSQL (used for storing processed video metadata and history)

---

## 🧠 How It Works

1. Extract transcript from YouTube video
2. Clean and preprocess text
3. Split into chunks (size: 500, overlap: 50)
4. Generate embeddings using sentence-transformers
5. Store embeddings in FAISS
6. Generate structured notes using LLM
7. On user query:

   * Convert question to embedding
   * Retrieve top-k relevant chunks
   * Pass context to LLM
   * Generate answer

---

## 🗄️ Database Design

PostgreSQL is used to persist processed video data and enable the history feature.

Each video record contains:

* `id`
* `url`
* `title`
* `notes` (stored as JSON: summary, detailed_notes, important_concepts)
* `created_at`

---

## 🧪 Sample API Response

### 📺 Process Video

**Input**

```json
{
  "url": "https://youtu.be/nAmC7SoVLd8"
}
```

**Output**

```json
{
  "success": true,
  "title": "LangChain Crash Course For Beginners | LangChain Tutorial",
  "notes": {
    "summary": [
      "Langchain is a framework for building applications on top of large language models",
      "It allows for the creation of custom applications using LLMs",
      "The framework integrates with tools like OpenAI and Hugging Face"
    ],
    "important_concepts": [
      "Langchain",
      "Large Language Models",
      "Agents",
      "Memory"
    ]
  }
}
```

---

### 💬 Ask Question

**Input**

```json
{
  "url": "https://youtu.be/nAmC7SoVLd8",
  "question": "What is LangChain?"
}
```

**Output**

```json
{
  "success": true,
  "answer": "LangChain is a framework that allows you to build applications on top of large language models (LLMs)."
}
```

---

## 📸 Screenshots

* Video input page
  ![Video Input](./frontend/public/assets/Video-input-page.jpg)

* Generated notes
  ![Notes](./frontend/public/assets/Generated-notes.jpg)

* Q&A response
  ![Q\&A](./frontend/public/assets/Q&A-response.jpg)

* History page
  ![History](./frontend/public/assets/History-page.png)

---

## ⚙️ Installation

### 1. Clone repository

```bash
git clone https://github.com/jaldeepsathvara/notestube.git
cd notestube
```

---

### 2. Backend setup

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

---

### 3. Frontend setup

```bash
cd frontend
npm install
ng serve
```

---

## 🔐 Environment Variables

Create `.env` file:

```
GROQ_API_KEY=your_api_key
DATABASE_URL=your_database_url
```

---

## 📌 Example Use Case

* Paste a YouTube lecture link
* Generate notes instantly
* Ask questions like:

> “What is self-attention?”

---

## 🎯 Key Learnings

* Built end-to-end RAG pipeline
* Implemented chunking + embedding + retrieval
* Used FAISS for semantic search
* Designed structured AI output (summary, concepts, detailed notes)
* Used PostgreSQL for persistent storage
* Built full-stack app with Angular + FastAPI

---

## 📈 Future Improvements

* Multi-video search
* Better retrieval tuning (top-k, ranking)
* Streaming responses
* Improved UI/UX

---

## 🙋‍♂️ Author

**Jaldeep Sathvara**
Full Stack + GenAI Engineer

* 🔗 LinkedIn: https://www.linkedin.com/in/jaldeep-sathvara-479281234
* 💻 GitHub: https://github.com/jaldeepsathvara

---