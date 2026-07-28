from pathlib import Path

from langchain_community.vectorstores import FAISS


INDEX_PATH = "data/faiss_index"


def create_vector_store(documents, embeddings):
    """
    Build FAISS index.
    """

    vector_db = FAISS.from_documents(
        documents,
        embedding=embeddings
    )

    Path(INDEX_PATH).mkdir(parents=True, exist_ok=True)

    vector_db.save_local(INDEX_PATH)

    return vector_db


def load_vector_store(embeddings):

    return FAISS.load_local(
        INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )