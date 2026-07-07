from langchain_core.prompts import PromptTemplate

# ============================================
# SUMMARIZER PROMPT
# ============================================

summarizer_prompt = PromptTemplate(
    input_variables=["context"],
    template="""
    You are an expert research summarizer.

    Summarize the following content clearly
    and concisely.

    Content:
    {context}

    Provide:
    - Key concepts
    - Important insights
    - Technical explanation
    """
)

# ============================================
# FACT CHECKER PROMPT
# ============================================

fact_checker_prompt = PromptTemplate(
    input_variables=["summary"],
    template="""
    You are an AI fact checker.

    Validate the following summary.

    Summary:
    {summary}

    Check for:
    - Incorrect statements
    - Hallucinations
    - Inconsistencies
    - Missing information

    Provide validation report.
    """
)

# ============================================
# REPORT GENERATOR PROMPT
# ============================================

report_generator_prompt = PromptTemplate(
    input_variables=["summary", "validation"],
    template="""
    Generate a professional research report.

    Summary:
    {summary}

    Validation:
    {validation}

    Structure:
    1. Introduction
    2. Key Findings
    3. Technical Details
    4. Validation Results
    5. Conclusion
    """
)

# ============================================
# RETRIEVAL QA PROMPT
# ============================================

retrieval_prompt = PromptTemplate(
    input_variables=["query", "context"],
    template="""
    Answer the user query using only the
    provided context.

    Query:
    {query}

    Context:
    {context}

    Provide an accurate answer.
    """
)