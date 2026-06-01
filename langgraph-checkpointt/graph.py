from langgraph.graph import StateGraph, END

from state import AgentState
from nodes import (
    input_node,
    validation_node,
    retry_node,
    human_review_node,
    response_node,
)


def validation_route(state):

    if state["valid"]:
        return "human_review"

    return "retry"


def approval_route(state):

    if state["approved"] == "yes":
        return "response"

    return "retry"


builder = StateGraph(AgentState)

builder.add_node("input", input_node)
builder.add_node("validation", validation_node)
builder.add_node("retry", retry_node)
builder.add_node("human_review", human_review_node)
builder.add_node("response", response_node)

builder.set_entry_point("input")

builder.add_edge("input", "validation")

builder.add_conditional_edges(
    "validation",
    validation_route,
    {
        "human_review": "human_review",
        "retry": "retry",
    }
)

builder.add_edge("retry", "validation")

builder.add_conditional_edges(
    "human_review",
    approval_route,
    {
        "response": "response",
        "retry": "retry",
    }
)

builder.add_edge("response", END)

graph = builder.compile()