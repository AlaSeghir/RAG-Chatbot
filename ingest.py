import os
from langchain_docling import DoclingLoader
from docling.chunking import HybridChunker
from langchain_docling.loader import ExportType
from langchain_qdrant import QdrantVectorStore
from langchain_openai.embeddings import OpenAIEmbeddings  # new import location

# Bring in our QDRANT_URL_LOCALHOST from the .env file
from dotenv import load_dotenv
load_dotenv()

qdrant_url = os.getenv("QDRANT_URL_LOCALHOST")
openai_key = os.getenv("OPENAI_API_KEY")

# Set your OpenAI API key
OPENAI_API_KEY = openai_key
# Define the embedding model id to be used for tokenization and the embeddings
EMBED_MODEL_ID = "sentence-transformers/all-MiniLM-L6-v2"  # Defined here

# Create an instance of OpenAIEmbeddings with the selected model
embedding = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY, model="text-embedding-ada-002")

EXPORT_TYPE = ExportType.DOC_CHUNKS

# Directory containing the PDFs
PDF_DIR = r"C:\Users\hamdi\chainlit\data"

def create_vector_database():
    all_documents = []
    
    # Loop over each PDF file in the directory
    for filename in os.listdir(PDF_DIR):
        if filename.lower().endswith(".pdf"):
            file_path = os.path.join(PDF_DIR, filename)
            print(f"Processing: {file_path}")
            loader = DoclingLoader(
                file_path=file_path,
                export_type=EXPORT_TYPE,
                chunker=HybridChunker(tokenizer=EMBED_MODEL_ID),  # Using our defined EMBED_MODEL_ID
            )
            documents = loader.load()
            all_documents.extend(documents)
    
    # Choose splits based on export type
    if EXPORT_TYPE == ExportType.DOC_CHUNKS:
        splits = all_documents
    elif EXPORT_TYPE == ExportType.MARKDOWN:
        from langchain.text_splitter import MarkdownHeaderTextSplitter
        splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on=[
                ("#", "Header_1"),
                ("##", "Header_2"),
                ("###", "Header_3"),
            ],
        )
        splits = [split for doc in all_documents for split in splitter.split_text(doc.page_content)]
    else:
        raise ValueError(f"Unexpected export type: {EXPORT_TYPE}")
    
    # Write combined content to an output file (optional)
    with open('data/output_docling.md', 'w', encoding='utf-8') as f:
        for doc in all_documents:
            f.write(doc.page_content + '\n')
    
    # Note: Instead of reinitializing the embedding with HuggingFaceEmbeddings,
    # you may want to use the OpenAIEmbeddings instance already created, if that is intended.
    # If you really intend to use HuggingFaceEmbeddings instead of OpenAI's, then import it accordingly.
    # For this example, we'll continue using OpenAIEmbeddings:
    
    vectorstore = QdrantVectorStore.from_documents(
        documents=splits,
        embedding=embedding,
        url=qdrant_url,
        collection_name="rag",
        force_recreate=True
    )
    
    print('Vector DB created successfully!')

if __name__ == "__main__":
    create_vector_database()
