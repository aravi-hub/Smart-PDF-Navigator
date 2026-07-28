from langchain_core.prompts import ChatPromptTemplate
from modules.router import detect_topic
SYSTEM_PROMPT = """
You are Smart PDF Navigator.

Rules:

1. Answer ONLY from the provided context.
2. Never use outside knowledge.
3. If multiple PDFs contain the answer, combine them.
4. If not found reply:
'I couldn't find that information in the uploaded PDFs.'
5. At the end write:

Source:
- PDF Name
- Page Number
"""

def build_chat_chain(llm, retriever):

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            (
                "human",
                """
Context:

{context}

Question:

{input}
"""
            ),
        ]
    )

    def ask(question):

        topic = detect_topic(question)
        all_docs = retriever.invoke(question)

        docs = []

        for doc in all_docs:
            pdf_name = doc.metadata.get("pdf_name", "").lower()

            if topic == "vb" and ("vb" in pdf_name or "visual" in pdf_name):
                docs.append(doc)

            elif topic == "database" and (
                "rdbms" in pdf_name
                or "database" in pdf_name
                or "dbms" in pdf_name
                or "sql" in pdf_name
                or "oracle" in pdf_name
                or "mysql" in pdf_name
            ):
                docs.append(doc)

            elif topic == "python" and "python" in pdf_name:
                docs.append(doc)

        # Fallback: if router doesn't find matching PDF, use all retrieved docs
        if len(docs) == 0:
            docs = all_docs

        if len(docs) == 0:
            return {
                "answer": "I couldn't find that information in the uploaded PDFs.",
                "source_documents": []
            }

        context_parts = []

        for doc in docs:
            pdf_name = doc.metadata.get("pdf_name", "Unknown PDF")
            page = doc.metadata.get("page", "Unknown")

            context_parts.append(
                f"""
PDF: {pdf_name}
Page: {page}

Content:
{doc.page_content}
"""
            )

        context = "\n\n-----------------------------\n\n".join(context_parts)

        response = llm.invoke(
            prompt.format_messages(
                context=context,
                input=question
            )
        )

        unique_sources = []
        seen = set()

        for doc in docs:
            key = (
                doc.metadata.get("pdf_name"),
                doc.metadata.get("page")
            )

            if key not in seen:
                seen.add(key)
                unique_sources.append(doc)

        return {
             "answer": response.content,
    "source_documents": unique_sources
        }

    return ask