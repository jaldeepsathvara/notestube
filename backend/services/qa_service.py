import os
import faiss
import numpy as np
from groq import Groq
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

class QaService:
    @staticmethod
    def answer_question(transcript:str, question:str) -> str:
        words = transcript.split()
        chunk_size = 500
        chunks = [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]
        model = SentenceTransformer('all-MiniLM-L6-v2')
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        embeddings = np.array(model.encode(chunks)).astype('float32')
        faiss.normalize_L2(embeddings)

        d = embeddings.shape[1]
        index = faiss.IndexFlatIP(d)
        index.add(embeddings)

        question_embedding = np.array(model.encode([question])).astype('float32')
        faiss.normalize_L2(question_embedding)
        D, I = index.search(question_embedding, k=5)
        relevant_chunks = [chunks[i] for i in I[0]]
        context = " ".join(relevant_chunks)

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role":"system",
                    "content":"You are a helpful assistant that answers questions based on the provided context."
                },
                {
                    "role":"user",
                    "content": f"Context: {context}\n\nQuestion: {question}\n\nAnswer:"
                }
            ]
        )

        return {
        "answer": response.choices[0].message.content
    }