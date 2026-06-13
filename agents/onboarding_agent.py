"""
Onboarding Agent
Guides first-time digital users step-by-step through YONO setup
and basic digital banking tasks (account activation, profile setup,
enabling first digital feature).
"""


def onboarding_agent(state: dict) -> dict:
    """
    Placeholder implementation.
    In production: this agent uses an LLM with a step-by-step
    walkthrough prompt template, grounded by RAG over SBI's
    onboarding documentation, and tracks the user's progress
    across turns (which step they're on).
    """
    state["response"] = (
        "Welcome to YONO! Let's get you started step by step.\n"
        "Step 1: Open the YONO app and tap 'Register'.\n"
        "Step 2: Enter your account number and registered mobile number.\n"
        "Step 3: Verify the OTP sent to your mobile.\n"
        "Step 4: Set up your MPIN.\n"
        "I'll guide you through each step — just tell me when you're ready for the next one."
    )
    return state
