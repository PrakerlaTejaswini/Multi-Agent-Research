import os

from langchain_groq import ChatGroq

from utils.prompts import report_generator_prompt


def generate_report(summary, validation):

    final_prompt = report_generator_prompt.format(
        summary=summary,
        validation=validation
    )

    llm = ChatGroq(
        api_key=os.environ["GROQ_API_KEY"],
        model_name="llama-3.1-8b-instant",
        temperature=0.7
    )

    response = llm.invoke(final_prompt)

    return response.content