from langchain_chroma import Chroma

from langchain_text_splitters import RecursiveCharacterTextSplitter

from utils.embeddings import load_embeddings


def create_vectorstore(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    embeddings = load_embeddings()

    vectorstore = Chroma(
        embedding_function=embeddings,
        persist_directory="./chroma_db"
    )

    batch_size = 100

    for i in range(0, len(chunks), batch_size):

        batch = chunks[i:i + batch_size]

        vectorstore.add_documents(batch)

    return vectorstore