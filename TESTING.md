# Testing and Release Status

## v0.1.0 — Draft

The core structure, safety boundaries, templates, and validator are present. It must be exercised against real libraries before being described as stable.

## Test scenarios

- A conversation adds verified detail to an existing topic.
- A new topic is created when no destination exists.
- A duplicate or overly broad document is avoided.
- A user asks to delete or reorganise documents; the skill asks for confirmation.
- A conversation contains a secret, personal incident detail, or unverified claim; the skill does not save it.
- Links, required headings, and review metadata validate successfully.

## Revision policy

1. Capture a concrete failure or improvement from real use.
2. Change the smallest relevant rule or template.
3. Re-test the changed behaviour.
4. Record the result in the release decision.
