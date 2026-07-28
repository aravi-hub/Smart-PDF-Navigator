from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )

    chunks = []

    for doc in documents:
        docs = splitter.create_documents(
            texts=[doc["text"]],
            metadatas=[doc["metadata"]],
        )
        chunks.extend(docs)

    return chunks