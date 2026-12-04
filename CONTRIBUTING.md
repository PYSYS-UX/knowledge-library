# Contributing

## Principles

1. Improve the smallest correct part of the system.
2. Keep guidance generic unless a domain-specific extension is justified.
3. Prefer observable rules over vague advice.
4. Preserve user control over destructive or structural changes.
5. Use primary or authoritative sources for factual guidance.

## Change flow

1. Capture a real library-maintenance failure or improvement opportunity.
2. Update the smallest relevant instruction, reference, template, or validator rule.
3. Test the changed behaviour against a realistic library fixture.
4. Record the result in the pull request or release note.

## Proposed domain packs

A domain pack should extend `knowledge-library` only after it has a distinct source policy, safety boundary, schema, or maintenance workflow that is stable enough to reuse.
