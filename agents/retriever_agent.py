def retrieve_documents(vectorstore, query):

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )

    docs = retriever.get_relevant_documents(query)

    return docs