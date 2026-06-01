from typing import TypedDict

class AgentState(TypedDict):
    user_input: str
    valid: bool
    retries: int
    approved: str
    response: str