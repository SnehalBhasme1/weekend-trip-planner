
from app.graph import trip_graph
from app.validation import validate_trip_input
from app.logger import logger, audit_approval


def main():

    print("\n===== AI WEEKEND TRIP PLANNER =====\n")

    try:
        destination = input("Enter destination: ")
        budget = float(input("Enter your total budget (INR): "))
        days = int(input("Enter number of days: "))

        preferences_input = input(
            "Enter preferences (food, adventure, nature): "
        )

        preferences = [
            item.strip()
            for item in preferences_input.split(",")
            if item.strip()
        ]

        validate_trip_input(destination, budget, days, preferences)

        initial_state = {
            "destination": destination.strip(),
            "budget": budget,
            "days": days,
            "preferences": preferences,
            "itinerary": None,
            "review_feedback": None,
            "revision_count": 0,
            "approved": False
        }

        print("\nGenerating your trip itinerary...\n")

        result = trip_graph.invoke(initial_state)

        logger.info("Itinerary generated for %s", destination)

        print("\nDo you approve this itinerary? (yes/no)")
        decision = input("Your decision: ").strip().lower()

        if decision == "yes":
            audit_approval("APPROVED")
            print("Itinerary approved!")
        else:
            audit_approval("REJECTED")
            print("Itinerary rejected.")

        print("\n========== YOUR TRIP ITINERARY ==========\n")
        print(result["itinerary"])

        print("\n========== REVIEW STATUS ==========\n")
        print(result["review_feedback"])

        print("\nApproved:", result["approved"])
        print("Revisions:", result["revision_count"])

    except ValueError as e:
        print(f"\nInvalid input: {e}")

    except Exception as e:
        print(f"\nSomething went wrong: {e}")


if __name__ == "__main__":
    main()
