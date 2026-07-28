from langchain_core.documents import Document


def summarize_documents(documents):

    text = ""

    for doc in documents:

        text += doc.page_content + "\n"

    if len(text) > 8000:
        text = text[:8000]

    return text