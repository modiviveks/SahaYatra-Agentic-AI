"""
Product Explainer Agent
Explains SBI products (FDs, insurance, mutual funds, UPI, etc.)
in simple, jargon-free language, grounded via RAG over SBI's
verified product catalog and FAQs.
"""


def product_explainer_agent(state: dict) -> dict:
    """
    Placeholder implementation.
    In production: retrieves relevant chunks from the vector DB
    (SBI product docs) and passes them to the LLM with a
    "simple language explanation" prompt template, in the
    user's detected language.
    """
    state["response"] = (
        "Here's a simple explanation based on SBI's official product information. "
        "(In production, this is generated via RAG over SBI's verified product "
        "catalog to ensure accuracy.)"
    )
    return state
