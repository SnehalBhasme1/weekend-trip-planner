
from typing import TypedDict, List, Optional


class TripState(TypedDict):
    destination: str
    budget: float
    days: int
    preferences: List[str]

    itinerary: Optional[str]
    review_feedback: Optional[str]

    revision_count: int
    approved: bool
