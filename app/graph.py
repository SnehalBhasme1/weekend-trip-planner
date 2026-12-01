
from langgraph.graph import StateGraph, START, END

from app.state import TripState
from app.nodes import (
    generate_itinerary,
    review_itinerary,
    revise_itinerary
)


MAX_REVISIONS = 3

def check_review(state: TripState):

    if state["approved"]:
        return "approved"

    if state["revision_count"] >= MAX_REVISIONS:
        return "max_reached"

    return "revise"



builder = StateGraph(TripState)

builder.add_node("generate", generate_itinerary)
builder.add_node("review", review_itinerary)
builder.add_node("revise", revise_itinerary)

builder.add_edge(START, "generate")
builder.add_edge("generate", "review")

builder.add_conditional_edges(
    "review",
    check_review,
    {
        "approved": END,
        "revise": "revise",
        "max_reached": END
    }
)

builder.add_edge("revise", "review")

trip_graph = builder.compile()
