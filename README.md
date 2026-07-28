<<<<<<< HEAD
# 📄 Smart PDF Navigator

> Production Ready Multi-PDF Conversational AI Assistant using LangChain, FAISS, HuggingFace Embeddings, OpenRouter LLM and Streamlit.

---

# 🚀 Overview

Smart PDF Navigator is an AI-powered application that allows users to upload multiple PDF documents and ask questions in natural language.

Instead of manually searching through hundreds of pages, users can simply ask questions and receive accurate answers along with the source PDF name and page number.

---

# ✨ Features

✅ Multiple PDF Upload

✅ AI Question Answering

✅ Semantic Search using FAISS

✅ HuggingFace Embeddings

✅ OpenRouter Llama 3.1 Integration

✅ Smart PDF Router

✅ Source Citation

✅ Chat History

✅ Multi-document Retrieval

✅ Fast Similarity Search

✅ Streamlit Dashboard

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| Streamlit | Web Interface |
| LangChain | AI Pipeline |
| FAISS | Vector Database |
| HuggingFace | Embeddings |
| OpenRouter | Large Language Model |
| PyMuPDF | PDF Extraction |
| dotenv | Environment Variables |

---

# 📁 Project Structure

```
Smart-PDF-Navigator/

│
├── app.py
│
├── modules/
│   ├── chat_engine.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── pdf_loader.py
│   ├── retriever.py
│   ├── router.py
│   ├── summary.py
│   ├── utils.py
│   └── vector_store.py
│
├── data/
│
├── asset/
│
├── requirements.txt
│
├── README.md
│
└── .env
```

---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Smart-PDF-Navigator.git
```

Go to project folder

```bash
cd Smart-PDF-Navigator
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install Packages

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```
OPENROUTER_API_KEY=YOUR_OPENROUTER_API_KEY
```

---

# ▶ Run Project

```bash
streamlit run app.py
```

or

```bash
python -m streamlit run app.py
```

---

# 📄 Workflow

```
Upload PDFs

↓

Extract Text

↓

Split into Chunks

↓

Generate Embeddings

↓

Store in FAISS

↓

User asks Question

↓

Similarity Search

↓

Smart PDF Router

↓

LLM Answer Generation

↓

Display Answer + Source
```

---

# 🤖 Smart PDF Router

The project automatically detects the topic of the user's question and retrieves the most relevant PDF before sending the context to the LLM.

Example

Question:

```
What is Normalization?
```

↓

Router

```
Database PDF
```

Question

```
What is Command Button?
```

↓

Router

```
VB PDF
```

Question

```
What is List in Python?
```

↓

Router

```
Python PDF
```

---

# 📚 Retrieval Pipeline

```
PDF

↓

PyMuPDF

↓

Chunking

↓

Embeddings

↓

FAISS Index

↓

Retriever

↓

Router

↓

LLM

↓

Answer
```

---

# 🧠 AI Stack

Embedding Model

```
sentence-transformers/all-MiniLM-L6-v2
```

Vector Store

```
FAISS
```

Language Model

```
meta-llama/llama-3.1-8b-instruct
```

Framework

```
LangChain
```

---

# 📌 Example

User

```
What is RDBMS?
```

Answer

```
RDBMS stands for Relational Database Management System.

Source:
RDBMS.pdf
Page 2
```

---

# 📈 Future Enhancements

- Voice Input
- OCR Support
- Image-based PDF Understanding
- PDF Summarization
- Multi-language Support
- Cloud Deployment
- User Authentication
- Chat Export (PDF)
- Dark Mode
- Keyword Analytics

---

# 🎯 Use Cases

- Students
- Researchers
- Teachers
- Law Documents
- Medical Records
- Company Documentation
- Research Papers
- Academic Notes

---

# 👨‍💻 Author

**Aravintha**

Artificial Intelligence & Machine Learning Enthusiast

---

# ⭐ If you like this project

Please give this repository a ⭐ on GitHub.

---

# 📜 License

This project is developed for educational and research purposes.
=======
# Smart PDF Navigator

## Project Overview

Smart PDF Navigator is a Multi-PDF Conversational AI Assistant built using RAG (Retrieval-Augmented Generation). Users can upload multiple PDF files and ask questions in natural language. The system retrieves relevant information using FAISS embeddings and generates accurate answers using an LLM.

---

## Features

- Multi PDF Upload
- Smart PDF Router
- Semantic Search
- FAISS Vector Database
- Chat History
- Confidence Score
- Related Pages
- Source Citation
- Modern Streamlit UI

---

## Technologies

- Python
- Streamlit
- LangChain
- Google Gemini Embeddings
- OpenRouter LLM
- FAISS
- PyMuPDF

---

## Installation

pip install -r requirements.txt

streamlit run app.py

---

## Folder Structure

modules/
app.py
requirements.txt
README.md

---

## Author

Aravinth
>>>>>>> ad9f4573 (first commit)
