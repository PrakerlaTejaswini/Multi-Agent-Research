from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.retriever_agent import retrieve_documents
from agents.summarizer_agent import summarize_documents
from agents.fact_checker_agent import fact_check
from agents.report_generator import generate_report

# ============================================
# AGENT STATE
# ============================================

class AgentState(TypedDict, total=False):

    query: str
    vectorstore: object

    docs: list
    summary: str
    validation: str
    report: str


# ============================================
# RETRIEVER NODE
# ============================================

def retrieve_node(state: AgentState):

    docs = retrieve_documents(
        state["vectorstore"],
        state["query"]
    )

    state["docs"] = docs

    return state


# ============================================
# SUMMARIZER NODE
# ============================================

def summarize_node(state: AgentState):

    summary = summarize_documents(
        state["docs"]
    )

    state["summary"] = summary

    return state


# ============================================
# FACT CHECK NODE
# ============================================

def fact_check_node(state: AgentState):

    validation = fact_check(
        state["summary"]
    )

    state["validation"] = validation

    return state


# ============================================
# REPORT GENERATOR NODE
# ============================================

def report_node(state: AgentState):

    report = generate_report(
        state["summary"],
        state["validation"]
    )

    state["report"] = report

    return state


# ============================================
# LANGGRAPH WORKFLOW
# ============================================

workflow = StateGraph(AgentState)

workflow.add_node("retrieve", retrieve_node)

workflow.add_node("summarize", summarize_node)

workflow.add_node("fact_check", fact_check_node)

workflow.add_node("generate_report", report_node)

workflow.set_entry_point("retrieve")

workflow.add_edge("retrieve", "summarize")

workflow.add_edge("summarize", "fact_check")

workflow.add_edge("fact_check", "generate_report")

workflow.add_edge("generate_report", END)

graph = workflow.compile()