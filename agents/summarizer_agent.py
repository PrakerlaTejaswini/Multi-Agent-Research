import os

from langchain_groq import ChatGroq

from utils.prompts import summarizer_prompt


def summarize_documents(docs):

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    final_prompt = summarizer_prompt.format(
        context=context
    )

    llm = ChatGroq(
        api_key=os.environ["GROQ_API_KEY"],
        model_name="llama-3.1-8b-instant",
        temperature=0.7
    )

    response = llm.invoke(final_prompt)

    return response.content