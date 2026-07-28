import streamlit as st

from modules.pdf_loader import load_multiple_pdfs
from modules.chunker import split_documents
from modules.embeddings import get_embeddings
from modules.vector_store import create_vector_store
from modules.retriever import build_retriever
from modules.llm import load_llm
from modules.chat_engine import build_chat_chain

st.set_page_config(
    page_title="Smart PDF Navigator",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Smart PDF Navigator")
st.write("Production Ready Multi PDF Conversational AI")


if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = None

if "indexed_files" not in st.session_state:
    st.session_state.indexed_files = []



with st.sidebar:

    st.header("Settings")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()



uploaded_files = st.file_uploader(
    "Upload PDF Files",
    type="pdf",
    accept_multiple_files=True
)

current_files = []

if uploaded_files:
    current_files = sorted([f.name for f in uploaded_files])


if uploaded_files:

    if (
        st.session_state.chat is None
        or
        current_files != st.session_state.indexed_files
    ):

        with st.spinner("Processing PDFs..."):

            documents = load_multiple_pdfs(uploaded_files)

            chunks = split_documents(documents)

            embeddings = get_embeddings()

            db = create_vector_store(
                chunks,
                embeddings
            )

            retriever = build_retriever(db)

            llm = load_llm()

            st.session_state.chat = build_chat_chain(
                llm,
                retriever
            )

            st.session_state.indexed_files = current_files

        st.success("✅ PDF Processing Completed")



for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])



question = st.chat_input("Ask anything about your PDFs...")

if question:

    if st.session_state.chat is None:

        st.warning("Upload PDF first.")

    else:

        st.session_state.messages.append(
            {
                "role":"user",
                "content":question
            }
        )

        with st.chat_message("user"):
            st.write(question)

        try:

            result = st.session_state.chat(question)

            answer = result["answer"]

            st.session_state.messages.append(
                {
                    "role":"assistant",
                    "content":answer
                }
            )

            with st.chat_message("assistant"):

                st.write(answer)

                st.markdown("### 📚 Sources")

                shown = set()

                for doc in result["source_documents"]:

                    key = (
                        doc.metadata["pdf_name"],
                        doc.metadata["page"]
                    )

                    if key not in shown:

                        shown.add(key)

                        st.write(
                            f"📄 {doc.metadata['pdf_name']} | Page {doc.metadata['page']}"
                        )

        except Exception as e:

            st.error(str(e))
            