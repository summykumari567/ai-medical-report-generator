import os
import numpy as np
import faiss
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class RAGEngine:
    def __init__(self, file_path="data/medical_guidelines.txt"):
        self.file_path = file_path
        self.text_chunks = []
        self.index = None
        self._prepare_index()

    def _read_file(self):
        with open(self.file_path, "r", encoding="utf-8") as f:
            return f.read()

    def _chunk_text(self, text, chunk_size=300):
        chunks = []
        for i in range(0, len(text), chunk_size):
            chunks.append(text[i:i+chunk_size])
        return chunks

    def _embed_text(self, text):
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding

    def _prepare_index(self):
        text = self._read_file()
        self.text_chunks = self._chunk_text(text)

        embeddings = []
        for chunk in self.text_chunks:
            emb = self._embed_text(chunk)
            embeddings.append(emb)

        embeddings = np.array(embeddings).astype("float32")

        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)

    def retrieve(self, query, top_k=2):
        query_embedding = self._embed_text(query)
        query_embedding = np.array([query_embedding]).astype("float32")

        distances, indices = self.index.search(query_embedding, top_k)

        retrieved_chunks = [self.text_chunks[i] for i in indices[0]]
        return "\n".join(retrieved_chunks)