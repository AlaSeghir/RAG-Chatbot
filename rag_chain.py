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
import chainlit as cl
from langchain.embeddings import OpenAIEmbeddings

# bring in our QDRANT_URL_LOCALHOST
from dotenv import load_dotenv
load_dotenv()


qdrant_url = os.getenv("QDRANT_URL_LOCALHOST")


openai_key = os.getenv("OPENAI_API_KEY")

# Set your OpenAI API key
OPENAI_API_KEY = openai_key

# Create an instance of OpenAIEmbeddings
embedding = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)



llm = OllamaLLM(
    model="gemma3:12b",
    base_url="http://ollama:11434"
)

def format_docs(docs):
    return "\n\n".join([d.page_content for d in docs])

async def get_rag_response(question: str) -> str:
    template = """Odgovori na sledeće pitanje na osnovu samo datog konteksta:

    {context}

    Pitanje: {question}

    Molim te, pruži odgovor na srpskom jeziku koristeći isključivo latinicu, vodeći računa o preciznosti, jasnoći i gramatičkoj ispravnosti.
    """

    prompt = ChatPromptTemplate.from_template(template)

    vectorstore = QdrantVectorStore.from_existing_collection(
        embedding=embedding,
        collection_name="rag",
        url=qdrant_url
    )
    retriever = vectorstore.as_retriever()

    runnable = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    # Run the full chain and return final result
    return await runnable.ainvoke(question, config=RunnableConfig())