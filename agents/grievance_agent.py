"""
Grievance Agent
Handles complaints and issues. Summarizes the conversation context
and hands off to a human support agent, preserving full context
so the customer doesn't have to repeat themselves.
"""


def grievance_agent(state: dict) -> dict:
    """
    Placeholder implementation.
    In production: this agent summarizes the conversation so far,
    classifies the grievance category/urgency, and creates a
    ticket (with full context) routed to the appropriate human
    support team via SBI's existing CRM/ticketing system.
    """
    state["response"] = (
        "I'm sorry you're facing this issue. I've noted the details and "
        "I'm connecting you with a support representative who will have "
        "the full context of our conversation, so you won't need to "
        "repeat yourself."
    )
    return state
