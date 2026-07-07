import os

from langchain_groq import ChatGroq

from utils.prompts import fact_checker_prompt


def fact_check(summary):

    final_prompt = fact_checker_prompt.format(
        summary=summary
    )

    llm = ChatGroq(
        api_key=os.environ["GROQ_API_KEY"],
        model_name="llama-3.1-8b-instant",
        temperature=0.7
    )

    response = llm.invoke(final_prompt)

    return response.content