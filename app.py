# import streamlit as st
# import tempfile
# import os

# from dotenv import load_dotenv

# from utils.pdf_loader import load_pdf
# from utils.vectorstore import create_vectorstore

# from agents.coordinator import graph

# # ============================================
# # LOAD ENV VARIABLES
# # ============================================

# load_dotenv()

# # ============================================
# # PAGE CONFIG
# # ============================================

# st.set_page_config(
#     page_title="Multi-Agent Research Assistant",
#     page_icon="🧠",
#     layout="wide"
# )

# # ============================================
# # TITLE
# # ============================================

# st.title("🧠 Multi-Agent Research Paper Analyzer")

# st.markdown("---")

# # ============================================
# # GROQ API KEY INPUT
# # ============================================

# groq_api_key = st.text_input(
#     "Enter GROQ API Key",
#     type="password"
# )

# # Save API Key to Environment
# if groq_api_key:
#     os.environ["GROQ_API_KEY"] = groq_api_key

# # ============================================
# # FILE UPLOADER
# # ============================================

# uploaded_file = st.file_uploader(
#     "Upload Research Paper (PDF)",
#     type=["pdf"]
# )

# # ============================================
# # QUERY INPUT
# # ============================================

# query = st.text_input(
#     "Ask questions about the research paper",
#     placeholder="Example: Explain the methodology used in the paper"
# )

# # ============================================
# # MAIN EXECUTION
# # ============================================

# if uploaded_file and query and groq_api_key:

#     if st.button("Generate Research Report"):

#         # ============================================
#         # SAVE TEMP PDF
#         # ============================================

#         with tempfile.NamedTemporaryFile(
#             delete=False,
#             suffix=".pdf"
#         ) as tmp_file:

#             tmp_file.write(uploaded_file.read())

#             temp_path = tmp_file.name

#         # ============================================
#         # LOAD PDF
#         # ============================================

#         with st.spinner("Loading Research Paper..."):

#             docs = load_pdf(temp_path)

#         # ============================================
#         # CREATE VECTORSTORE
#         # ============================================

#         with st.spinner("Creating Vector Database..."):

#             vectorstore = create_vectorstore(docs)

#         # ============================================
#         # INITIAL GRAPH STATE
#         # ============================================

#         initial_state = {
#             "query": query,
#             "vectorstore": vectorstore
#         }

#         # ============================================
#         # EXECUTE MULTI-AGENT GRAPH
#         # ============================================

#         with st.spinner("Running Multi-Agent Workflow..."):

#             result = graph.invoke(initial_state)

#         # ============================================
#         # DISPLAY RESULT
#         # ============================================

#         st.success("Research Report Generated Successfully!")

#         st.markdown("---")

#         st.subheader("📄 Final Research Report")

#         st.write(result["report"])

# else:

#     st.info(
#         "Upload a Research Paper, Enter Query, and Provide GROQ API Key"
#     )





# ============================================
# app.py
# MULTI-AGENT RESEARCH ASSISTANT
# ============================================

import streamlit as st
import tempfile
import os

from dotenv import load_dotenv

from utils.pdf_loader import load_pdf
from utils.vectorstore import create_vectorstore

from agents.coordinator import graph

# ============================================
# LOAD ENV VARIABLES
# ============================================

load_dotenv()

# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🧠",
    layout="wide"
)

# ============================================
# CUSTOM CSS
# ============================================

st.markdown("""
<style>

.stApp{
    background:#F5F7FB;
}
}

.stButton>button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    font-size: 18px;
}

.stTextInput>div>div>input {
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)

# ============================================
# SIDEBAR
# ============================================

with st.sidebar:

    st.title("⚡ AI Research Assistant")

    st.markdown("""
    ### Features
    
    ✔ Multi-Agent Workflow  
    ✔ Multi-PDF RAG  
    ✔ ChromaDB Retrieval  
    ✔ Research Summarization  
    ✔ Fact Checking  
    ✔ Report Generation  
    """)

    st.markdown("---")

    st.info(
        "Upload multiple research papers and ask technical questions."
    )

# ============================================
# TITLE
# ============================================

st.title("🧠 Multi-Agent Research Paper Analyzer")

st.markdown("---")

# ============================================
# GROQ API KEY
# ============================================

groq_api_key = st.text_input(
    "Enter GROQ API Key",
    type="password"
)

if groq_api_key:
    os.environ["GROQ_API_KEY"] = groq_api_key

# ============================================
# MULTI PDF UPLOAD
# ============================================

uploaded_files = st.file_uploader(
    "Upload Research Papers (PDF)",
    type=["pdf"],
    accept_multiple_files=True
)

# ============================================
# SHOW FILES
# ============================================

if uploaded_files:

    st.subheader("📚 Uploaded Research Papers")

    for file in uploaded_files:

        st.write(f"✅ {file.name}")

# ============================================
# QUERY INPUT
# ============================================

query = st.text_input(
    "Enter Research Query",
    placeholder="Example: Explain the RAG architecture used in the paper"
)

# ============================================
# MAIN EXECUTION
# ============================================

if uploaded_files and query and groq_api_key:

    if st.button("Generate Research Report"):

        all_docs = []

        # ============================================
        # LOAD PDFs
        # ============================================

        with st.spinner("Loading Research Papers..."):

            for uploaded_file in uploaded_files:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as tmp_file:

                    tmp_file.write(uploaded_file.read())

                    temp_path = tmp_file.name

                docs = load_pdf(temp_path)

                all_docs.extend(docs)

        # ============================================
        # VECTORSTORE
        # ============================================

        with st.spinner("Creating Vector Database..."):

            vectorstore = create_vectorstore(all_docs)

        # ============================================
        # GRAPH STATE
        # ============================================

        initial_state = {
            "query": query,
            "vectorstore": vectorstore
        }

        # ============================================
        # RUN GRAPH
        # ============================================

        with st.spinner("Running Multi-Agent Workflow..."):

            result = graph.invoke(initial_state)

        # ============================================
        # SUCCESS
        # ============================================

        st.success("✅ Research Report Generated Successfully")

        st.markdown("---")

        # ============================================
        # METRICS
        # ============================================

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                label="PDFs Uploaded",
                value=len(uploaded_files)
            )

        with col2:
            st.metric(
                label="Agents Used",
                value="4"
            )

        with col3:
            st.metric(
                label="Retrieved Chunks",
                value=len(result["docs"])
            )

        with col4:
            st.metric(
                label="Workflow",
                value="Completed"
            )

        st.markdown("---")

        # ============================================
        # WORKFLOW
        # ============================================

        st.subheader("🧠 Multi-Agent Workflow")

        st.markdown("""
        1. 📥 Retriever Agent → Retrieved relevant chunks from ChromaDB  
        2. 📝 Summarizer Agent → Generated technical summary  
        3. ✅ Fact Checker Agent → Validated AI response  
        4. 📄 Report Generator → Created final structured report  
        """)

        st.markdown("---")

        # ============================================
        # RETRIEVED DOCS
        # ============================================

        with st.expander("📚 Retrieved Context"):

            for i, doc in enumerate(result["docs"]):

                st.write(f"### Chunk {i+1}")

                st.write(doc.page_content[:1000])

                st.markdown("---")

        # ============================================
        # SUMMARY
        # ============================================

        with st.expander("📝 AI Summary"):

            st.write(result["summary"])

        # ============================================
        # FACT CHECK
        # ============================================

        with st.expander("✅ Fact Checking Results"):

            st.write(result["validation"])

        # ============================================
        # FINAL REPORT
        # ============================================

        st.subheader("📄 Final Research Report")

        st.markdown(result["report"])

        st.markdown("---")

        # ============================================
        # FOOTER
        # ============================================

        st.caption(
            "Built using LangGraph, ChromaDB, HuggingFace Embeddings, and Groq LLMs"
        )

else:

    st.info(
        "Upload PDFs, Enter Query, and Provide GROQ API Key"
    )