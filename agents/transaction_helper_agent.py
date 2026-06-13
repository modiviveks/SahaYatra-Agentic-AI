"""
Transaction Helper Agent
Guides users through setting up digital transactions (UPI, FD creation,
auto-sweep, fund transfers) up to the confirmation step.

IMPORTANT: This agent NEVER executes a transaction directly.
It prepares the request and hands off to SBI's existing
OTP/biometric confirmation flow before any core banking API call.
"""


def transaction_helper_agent(state: dict) -> dict:
    """
    Placeholder implementation.
    In production: this agent identifies the target transaction type,
    walks the user through required inputs conversationally, then
    triggers SBI's existing secure confirmation (OTP/biometric) flow.
    Execution happens only through SBI Core Banking APIs after
    successful confirmation.
    """
    state["response"] = (
        "I can help you set this up. I'll walk you through the details, "
        "and once you're ready, you'll confirm the final step using your "
        "registered OTP or biometric — just like you normally would. "
        "I won't make any changes without your explicit confirmation."
    )
    return state
