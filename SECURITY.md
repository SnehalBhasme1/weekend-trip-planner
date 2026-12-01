# Security

## API Key Protection

- The Groq API key is stored in `.env`.
- `.env` is excluded through `.gitignore` and `.dockerignore`.
- The API key is loaded at runtime using environment configuration.
- Never commit or share `.env`.

## Input Validation

- Destination cannot be empty.
- Budget must be positive and cannot exceed ₹10,00,000.
- Trip duration must be between 1 and 14 days.
- At least one valid preference is required.

## Approval

- The generated itinerary is shown to the user before final approval.
- The user can approve or reject the itinerary.
- The user's decision is recorded in the audit log.
- The application does not make bookings or payments.

## Error Handling and Logging

- Application errors and node execution failures are logged.
- Review decisions and user approval decisions are recorded.
- Logs should not contain API keys or other secrets.

## Responsible Use

- Itinerary costs and travel details are AI-generated estimates.
- Users should independently verify prices, availability, and travel information before making plans.