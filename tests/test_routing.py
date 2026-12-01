
from app.graph import check_review


def test_approved_itinerary():
    state = {
        "approved": True,
        "revision_count": 0
    }
    assert check_review(state) == "approved"


def test_revision_required():
    state = {
        "approved": False,
        "revision_count": 1
    }
    assert check_review(state) == "revise"


def test_max_revisions_reached():
    state = {
        "approved": False,
        "revision_count": 3
    }
    assert check_review(state) == "max_reached"
