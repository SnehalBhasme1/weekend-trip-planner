def validate_trip_input(destination, budget, days, preferences):

    if not isinstance(destination, str) or not destination.strip():
        raise ValueError("Destination cannot be empty.")

    if budget <= 0 or budget > 1000000:
        raise ValueError("Budget must be between ₹1 and ₹10,00,000.")

    if days < 1 or days > 14:
        raise ValueError("Trip duration must be between 1 and 14 days.")

    if not preferences:
        raise ValueError("Please enter at least one preference.")

    if not all(isinstance(p, str) and p.strip() for p in preferences):
        raise ValueError("Preferences must contain valid text.")

    return True
