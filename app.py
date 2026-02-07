# app.py
import os
import io
import streamlit as st
from typing import List
import fitz  # PyMuPDF

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# Import ChatGroq from the Groq integration package
try:
    from langchain_groq import ChatGroq
except Exception as e:
    st.error("⚠️ Could not import ChatGroq. Run: pip install langchain-groq")
    raise e

# -------------------------
# Helper functions
# -------------------------
def extract_text_from_pdf_bytes(pdf_bytes: bytes) -> str:
    """Extract text from PDF bytes using PyMuPDF."""
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    text_pages = []
    for page in doc:
        page_text = page.get_text() or ""
        text_pages.append(page_text)
    doc.close()
    return "\n\n".join(text_pages)


def build_documents_from_uploaded_files(uploaded_files) -> List[Document]:
    """Convert uploaded PDFs to LangChain Documents."""
    docs = []
    for uploaded_file in uploaded_files:
        name = uploaded_file.name
        raw_bytes = uploaded_file.read()
        text = extract_text_from_pdf_bytes(raw_bytes)
        if not text.strip():
            st.warning(f"No extractable text in {name}. (Scanned PDFs may require OCR.)")
            continue
        docs.append(Document(page_content=text, metadata={"source": name}))
    return docs


def chunk_documents(docs: List[Document], chunk_size: int = 1000, chunk_overlap: int = 200) -> List[Document]:
    """Split documents into smaller chunks for embedding."""
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    split_docs = []
    for d in docs:
        chunks = splitter.split_text(d.page_content)
        for i, c in enumerate(chunks):
            md = dict(d.metadata)
            md.update({"chunk": i})
            split_docs.append(Document(page_content=c, metadata=md))
    return split_docs


# -------------------------
# Streamlit UI
# -------------------------
st.set_page_config(page_title="RAG Research Assistant (Groq GPT-OSS 120B)", layout="wide")
st.title("📚 RAG Research Assistant — Groq GPT-OSS 120B")
st.markdown(
    """
Upload research paper PDFs → Build a vector index → Ask questions.  
Uses **SentenceTransformer embeddings + Chroma + Groq GPT-OSS 120B**.
"""
)

with st.sidebar:
    st.header("⚙️ Settings")
    api_key_input = st.text_input("🔑 Groq API Key (or set GROQ_API_KEY env var)", type="password")
    # Note: Groq periodically decommissions model IDs; use a currently supported one from Groq docs if this fails.
    model_name = st.text_input("🧠 Groq Model Name", value="llama-3.3-70b-versatile")
    k_results = st.number_input("Retriever top-k results", min_value=1, max_value=10, value=3)
    chunk_size = st.number_input("Chunk size", min_value=200, max_value=4000, value=1000, step=100)
    chunk_overlap = st.number_input("Chunk overlap", min_value=0, max_value=1000, value=200, step=50)
    st.markdown("---")
    st.markdown("⚠️ If PDFs are scanned images, run OCR before uploading.")
    st.caption("If you get a model decommissioned error, pick a supported model from Groq docs: https://console.groq.com/docs/deprecations")

# Handle API key input
GROQ_API_KEY = api_key_input.strip() or os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    st.warning("Please provide your Groq API key (sidebar or environment variable).")
    st.stop()

# -------------------------
# Step 1 — Upload PDFs
# -------------------------
st.subheader("Step 1 — Upload PDF(s)")
uploaded_files = st.file_uploader("Upload one or more PDFs", type=["pdf"], accept_multiple_files=True)

if uploaded_files:
    st.info(f"{len(uploaded_files)} file(s) uploaded. Click 'Build Index' to start processing.")
    if st.button("Build Index"):
        with st.spinner("🔍 Extracting text from PDFs..."):
            docs = build_documents_from_uploaded_files(uploaded_files)

        if not docs:
            st.error("No text extracted. Try another file or run OCR first.")
        else:
            split_docs = chunk_documents(docs, chunk_size=int(chunk_size), chunk_overlap=int(chunk_overlap))
            st.success(f"✅ Extracted {len(split_docs)} chunks of text.")

            # Build embeddings and store in Chroma
            st.info("🔢 Generating embeddings and building Chroma index...")
            embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
            texts = [d.page_content for d in split_docs]
            metadatas = [d.metadata for d in split_docs]

            try:
                vectordb = Chroma.from_texts(texts=texts, embedding=embeddings, metadatas=metadatas)
                st.session_state["vectordb"] = vectordb
                st.success("✅ Vector index built! Proceed to Step 2.")
            except Exception as e:
                st.error(f"Error creating Chroma store: {e}")
else:
    st.info("Upload your PDFs above to begin.")

# -------------------------
# Step 2 — Ask Questions
# -------------------------
st.markdown("---")
st.subheader("Step 2 — Ask Questions")

if "vectordb" not in st.session_state:
    st.info("Build an index first in Step 1.")
else:
    query = st.text_input("Ask a question about your uploaded PDFs:")
    if st.button("Ask"):
        if not query.strip():
            st.warning("Please enter a question.")
        else:
            vectordb: Chroma = st.session_state["vectordb"]
            retriever = vectordb.as_retriever(search_kwargs={"k": int(k_results)})

            os.environ["GROQ_API_KEY"] = GROQ_API_KEY

            try:
                llm = ChatGroq(
                    api_key=GROQ_API_KEY,
                    model=model_name,
                    temperature=0.0,
                    max_tokens=1024,
                )

                # Retrieve relevant documents
                # LangChain retriever API differs across versions:
                # - Newer: retriever.invoke(query)
                # - Older: retriever.get_relevant_documents(query)
                with st.spinner("🔍 Searching documents..."):
                    if hasattr(retriever, "invoke"):
                        docs = retriever.invoke(query)
                    else:
                        docs = retriever.get_relevant_documents(query)
                
                if not docs:
                    st.warning("No relevant documents found. Try rephrasing your question.")
                else:
                    # Create prompt template
                    template = """Use the following pieces of context to answer the question at the end.
If you don't know the answer, just say that you don't know, don't try to make up an answer.

Context:
{context}

Question: {question}

Answer:"""
                    
                    prompt = PromptTemplate.from_template(template)
                    
                    # Format context from retrieved documents
                    context = "\n\n".join([f"Document {i+1}:\n{doc.page_content}" for i, doc in enumerate(docs)])
                    
                    # Create chain
                    chain = prompt | llm | StrOutputParser()
                    
                    with st.spinner("🧠 Thinking..."):
                        answer = chain.invoke({"context": context, "question": query})

                    st.markdown("### 🧩 Answer")
                    st.write(answer)

                    st.markdown("### 📚 Sources")
                    for i, doc in enumerate(docs):
                        md = doc.metadata if hasattr(doc, "metadata") else {}
                        source = md.get("source", "unknown")
                        chunk_idx = md.get("chunk", None)
                        st.write(f"**{i+1}. Source:** {source} (chunk {chunk_idx})")
                        preview = doc.page_content[:400].strip()
                        st.text(preview + ("..." if len(doc.page_content) > 400 else ""))

            except Exception as e:
                st.error(f"Error running Groq LLM: {e}")
                st.exception(e)
