# Obsidian Integration

## Decision

Keep repository Markdown as the canonical source. Obsidian is an optional local reading and linking interface; GitHub Wiki is not a second source of truth.

## Link policy

- **Portable default:** use relative Markdown links, such as `[Passwords](../identity/passwords.md)`. They work in GitHub, Obsidian, static sites, and editors.
- **Obsidian enhancement:** where the library owner wants it, add `[[wikilinks]]` alongside the portable link in maps of content and navigation blocks.
- **Do not depend on wikilinks alone** in a public repository: different renderers treat them differently.
- Use `aliases` in frontmatter to preserve discoverability after a rename.

## Recommended files

```text
library.yaml             # schema version, link style, source policy
Security Library.md      # unique Obsidian landing note
<topic>/<Topic>.md       # unique map of content for each topic
```

## Obsidian vault hygiene

Keep personal layout, workspace state, community-plugin state, and credentials out of a public repository. Prefer a separate private vault configuration or a carefully reviewed `.gitignore`.

## GitHub

Use the repository README and Markdown files for public documentation. GitHub Wiki is a separate documentation area and should remain disabled unless its content has a deliberately separate purpose.
