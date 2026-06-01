# LangGraph Stateful Agent Architecture

## Node Roles

Input Node
- Receives user input.

Validation Node
- Checks whether input is valid.

Retry Node
- Handles failed validation.
- Increments retry count.

Human Review Node
- Allows a user to approve or reject.

Response Node
- Produces final output.

## Routing Logic

Input
→ Validation

Validation
→ Human Review (if valid)

Validation
→ Retry (if invalid)

Human Review
→ Response (if approved)

Human Review
→ Retry (if rejected)

Retry
→ Validation