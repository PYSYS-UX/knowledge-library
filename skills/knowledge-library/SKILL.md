---
name: knowledge-library
description: "Use when building, updating, organising, or maintaining a Markdown knowledge library."
version: 0.1.0
license: MIT
compatibility: "A skills-compatible agent with file read/write and web research tools."
metadata:
  author: PYSYS UX
  status: draft
---

# Knowledge Library

## Trigger

Use this skill when the user asks to create, organise, review, update, categorise, index, or maintain a Markdown knowledge library. Also use it when a conversation produces durable knowledge that clearly belongs in a known library document.

## Outcome

Maintain a library that is easy to browse, trustworthy, and able to grow without breaking its reading order. Save durable knowledge in the smallest correct Markdown document and report the exact file changed.

## Boundaries

- Never store passwords, API keys, private keys, credentials, personal data, raw incident evidence, or raw chat transcripts.
- Do not automatically delete, merge, rename, relocate, or structurally reorganise user documents. Explain the proposed change and obtain approval first.
- Do not save unverified claims as fact. Research material claims or label them as an open question.
- Preserve the library’s existing conventions before introducing new ones.
- Do not create a document when an existing page can be improved with a section or link.

## Read first

1. Locate the library root from the user’s stated path, a `README.md`, or a `library.yaml` manifest.
2. Read the root README, nearest instructions, relevant indexes, and the candidate topic document.
3. Read related documents before deciding whether a new document is necessary.
4. Read [references/update-decision.md](references/update-decision.md) before editing a library from a conversation.
5. Read [references/library-lifecycle.md](references/library-lifecycle.md) when creating or redesigning a library.
6. Read [references/hermes-integration.md](references/hermes-integration.md) before configuring this skill for Hermes.
7. Read [references/obsidian-integration.md](references/obsidian-integration.md) before adding Obsidian links or GitHub documentation choices.
8. Read [references/tool-awareness.md](references/tool-awareness.md) before documenting installed or proposed tools.

## Capture and update loop

1. **Run a capture pass before ending substantive topical work.** Scan the conversation for at least one reusable explanation, decision, checklist, verified source, correction, or learning step; save it when the update rule permits. Do not turn casual discussion into an archive.
2. **Choose the destination.** Prefer the narrowest existing topic page. When a conversation expands knowledge about an existing subject—such as devices, networks, or security—update that subject page rather than creating a parallel note. Keep storage by topic; maintain learning order in a separate path or index.
3. **Check provenance.** Use primary or authoritative sources for material factual claims. Preserve user decisions as attributed local context, not universal fact.
4. **Write concisely.** Lead with the main point. Add one practical action, one caution, relevant organisation context, links, and sources where appropriate.
5. **Update metadata.** Keep title, type, tags, status, and reviewed date consistent with the library’s format. Get the current date from the system rather than guessing.
6. **Validate.** Check paths, relative links, required structure, and duplication. Run the bundled validator when it fits the library.
7. **Report.** Name the exact changed file and state what durable knowledge was added.

## Automatic update rule

Update an existing document without asking when all conditions are true:

- the target file is unambiguous;
- the content is durable and relevant;
- the change is additive or a clear correction;
- the factual basis is verified or the user explicitly asked to save their own decision;
- no sensitive material is being written; and
- no deletion, move, merge, or broad structural change is involved.

Ask one focused question when any condition fails. If the user asks to “save this,” explain the destination if multiple documents are plausible.

## Library shape

Use this minimal structure unless the existing library has a better established convention:

```text
library/
├── README.md              # purpose, navigation, style, maintenance
├── 00-start-here/         # orientation and first actions
├── <topic-folders>/       # stable topic-first storage
├── learning-paths/        # deliberate start-to-finish order
├── templates/             # reusable document structures
└── sources/               # trusted source policy/index
```

Do not use folder position as a learning sequence. New content belongs in its topic folder; learning paths link to topics in the recommended order.

## Obsidian and GitHub compatibility

Use relative Markdown links as the portable default. Add Obsidian wikilinks only when the library manifest requests `link_style: dual` or `link_style: wikilink`; maintain a unique landing note and topic maps of content. Do not create a GitHub Wiki as a duplicate source unless the user explicitly gives it a distinct purpose.

## Content style

Use the library’s house style. For a focused quick reference, use:

- **→ Main idea:** one useful sentence.
- **🟢 Do this now:** a small safe action list.
- **🔴 Avoid:** common mistakes or real risks.
- **🟣 Organisation lens:** only when it adds a distinct organisational action.
- **🧭 Learn next:** one or two useful links.
- **Sources:** only sources that support factual claims.

Use emoji as scan markers, never as the only way to communicate meaning. GitHub-style alerts can add colour in compatible renderers, but content must remain clear in plain Markdown.

## Maintenance cadence

- Update a page when a conversation adds durable verified value.
- Review after a material incident, policy/tool change, source correction, or the library’s scheduled review date.
- Prefer a small correction over a full rewrite.
- Keep a changelog only when the library or its readers benefit from it; do not create process burden for a small personal library.

## Evolution

Keep `knowledge-library` as the generic core. Create a separate companion skill only when a domain needs a stable, distinct workflow, source policy, safety boundary, or data schema. Examples: `security-library`, `research-library`, or `course-library`.

## Completion check

Before claiming completion, verify that the correct file changed, its links and required structure remain valid, the change is sourced or clearly attributed, and no sensitive content was added.
