import os
from typing import Iterable
from langchain_core.documents import Document as LCDocument
from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import Runnable, RunnablePassthrough, RunnableConfig
from langchain.schema import StrOutputParser
from langchain.callbacks.base import BaseCallbackHandler
from langchain_ollama import OllamaLLM
from langchain_qdrant import QdrantVectorStore
import chainlit as cl
from langchain.embeddings import OpenAIEmbeddings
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

@cl.on_chat_start
async def on_chat_start():
    template = """Odgovori na sledeće pitanje na osnovu samo datog konteksta:

    {context}

    Pitanje: {question}

Molim te, pruži odgovor na srpskom jeziku koristeći isključivo latinicu, vodeći računa o preciznosti, jasnoći i gramatičkoj ispravnosti.
"""
    prompt = ChatPromptTemplate.from_template(template)

    def format_docs(docs):
        return "\n\n".join([d.page_content for d in docs])
    
    # Use the previously created OpenAIEmbeddings instance without reassigning it:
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

    cl.user_session.set("runnable", runnable)

@cl.on_message
async def on_message(message: cl.Message):
    runnable = cl.user_session.get("runnable")  # type: Runnable
    msg = cl.Message(content="")

    class PostMessageHandler(BaseCallbackHandler):
        """
        Callback handler for handling the retriever and LLM processes.
        Used to post the sources of the retrieved documents as a Chainlit element.
        """
        def __init__(self, msg: cl.Message):
            super().__init__()
            self.msg = msg
            self.sources = set()  # To store unique pairs

        def on_retriever_end(self, documents, *, run_id, parent_run_id, **kwargs):
            for d in documents:
                source_page_pair = (d.metadata['source'], d.metadata['page'])
                self.sources.add(source_page_pair)

        def on_llm_end(self, response, *, run_id, parent_run_id, **kwargs):
            if self.sources:
                sources_text = "\n".join([f"{source}#page={page}" for source, page in self.sources])
                self.msg.elements.append(
                    cl.Text(name="Sources", content=sources_text, display="inline")
                )

    async for chunk in runnable.astream(
        message.content,
        config=RunnableConfig(callbacks=[
            cl.LangchainCallbackHandler(),
            PostMessageHandler(msg)
        ]),
    ):
        await msg.stream_token(chunk)

    await msg.send()
