from fastapi import FastAPI
from pydantic import BaseModel
from chainlit.utils import mount_chainlit
from rag_chain import get_rag_response
import asyncio
import chainlit as cl
import os
from typing import Iterable
from langchain_core.documents import Document as LCDocument
from langchain.prompts import ChatPromptTemplate
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain.schema.runnable import Runnable, RunnablePassthrough, RunnableConfig
from langchain.schema import StrOutputParser
from langchain.callbacks.base import BaseCallbackHandler
from langchain_ollama import OllamaLLM
from langchain_qdrant import QdrantVectorStore
from langchain_ollama import OllamaLLM




app = FastAPI()

qdrant_url = os.getenv("QDRANT_URL_LOCALHOST")




# Select the embedding model
EMBED_MODEL_ID = "sentence-transformers/all-MiniLM-L6-v2"


llm = OllamaLLM(
    model="gemma3:4b",
    base_url="http://ollama:11434"
)


class Question(BaseModel):
    question: str

@app.post("/ask")
async def ask_question(data: Question):
    answer = await get_rag_response(data.question)
    return {"answer": answer}

mount_chainlit(app=app, target="rag-chainlit-deepseek.py")