"""
Orchestrator (Supervisor) Agent for SahaYatra
Routes incoming customer messages to the appropriate specialist agent
using LangGraph's supervisor multi-agent pattern.
"""

from langgraph.graph import StateGraph, END
from typing import TypedDict, Literal

from agents.onboarding_agent import onboarding_agent
from agents.product_explainer_agent import product_explainer_agent
from agents.transaction_helper_agent import transaction_helper_agent
from agents.grievance_agent import grievance_agent
from agents.financial_literacy_agent import financial_literacy_agent


class AgentState(TypedDict):
    user_message: str
    language: str
    intent: str
    response: str


def detect_intent(state: AgentState) -> AgentState:
    """
    Placeholder intent classifier.
    In production: replaced with an LLM call / fine-tuned classifier
    that also performs language detection (via IndicTrans2 / Bhashini).
    """
    message = state["user_message"].lower()

    if any(word in message for word in ["open", "kyc", "register", "sign up", "create account"]):
        state["intent"] = "onboarding"
    elif any(word in message for word in ["what is", "explain", "tell me about", "benefits"]):
        state["intent"] = "product_info"
    elif any(word in message for word in ["set up", "transfer", "pay", "upi", "fd", "deposit"]):
        state["intent"] = "transaction"
    elif any(word in message for word in ["complaint", "issue", "problem", "not working"]):
        state["intent"] = "grievance"
    else:
        state["intent"] = "literacy"

    return state


def route(state: AgentState) -> Literal[
    "onboarding", "product_info", "transaction", "grievance", "literacy"
]:
    return state["intent"]


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("detect_intent", detect_intent)
    graph.add_node("onboarding", onboarding_agent)
    graph.add_node("product_info", product_explainer_agent)
    graph.add_node("transaction", transaction_helper_agent)
    graph.add_node("grievance", grievance_agent)
    graph.add_node("literacy", financial_literacy_agent)

    graph.set_entry_point("detect_intent")

    graph.add_conditional_edges(
        "detect_intent",
        route,
        {
            "onboarding": "onboarding",
            "product_info": "product_info",
            "transaction": "transaction",
            "grievance": "grievance",
            "literacy": "literacy",
        },
    )

    for node in ["onboarding", "product_info", "transaction", "grievance", "literacy"]:
        graph.add_edge(node, END)

    return graph.compile()


if __name__ == "__main__":
    app = build_graph()
    result = app.invoke({
        "user_message": "How do I set up UPI on YONO?",
        "language": "en",
        "intent": "",
        "response": "",
    })
    print(result["response"])
