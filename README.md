# Knowledge Library

A portable Agent Skill for building and maintaining durable Markdown knowledge libraries.

**→ Main idea:** capture useful, verified knowledge from work and conversations in the right document—without turning a library into an unsearchable chat archive.

## What it does

- Creates a topic-first Markdown library with clear indexes and templates.
- Finds the existing document that best fits a durable new insight.
- Updates that document when the context and evidence are clear.
- Creates a new topic only when the library has a genuine gap.
- Preserves reading paths separately from storage order, so later additions do not scramble learning sequences.
- Maintains sources, links, review dates, and simple structure checks.

> [!TIP]
> **Designed for gradual learning:** one focused document can grow as you explore a topic in later conversations.

## What it does not do

- It does not save every conversation.
- It does not store secrets, private incident details, credentials, or raw transcripts.
- It does not silently delete, merge, or reorganise documents.
- It does not treat unverified model output as library knowledge.

## Repository map

```text
knowledge-library/
├── skills/knowledge-library/
│   ├── SKILL.md                    # portable skill entry point
│   ├── references/
│   │   ├── library-lifecycle.md    # create, capture, review, evolve
│   │   └── update-decision.md      # when to update vs ask
│   ├── templates/
│   │   ├── library-readme.md
│   │   ├── quick-reference.md
│   │   └── library.yaml
│   └── scripts/
│       └── validate_library.py     # dependency-free structural checks
├── AGENTS.md                       # contributor and agent rules
├── CONTRIBUTING.md
├── INSTALL.md
├── ROADMAP.md
├── TESTING.md
└── LICENSE                         # MIT
```

## The update behaviour

When a conversation produces **durable knowledge** and a fitting Markdown page already exists, the skill updates that page by default. For example, a conversation about home Wi-Fi security can improve `devices-and-networks/home-wi-fi.md` rather than creating a second note.

It asks before a change when the destination is ambiguous, the information is unverified or sensitive, or the change would delete, merge, or reorganise user documents.

## A library, not PARA

Use **topic-first folders** as stable storage. Use separate `learning-paths/` or `indexes/` pages for start-to-finish learning order. This prevents a new note from disrupting the sequence of a growing library.

## Install

See [INSTALL.md](INSTALL.md). The full `skills/knowledge-library/` directory must remain intact because `SKILL.md` links to its supporting files.

## Evolution model

Start with one generic skill. Add **domain packs** only when a domain develops stable, repeatable needs:

- `security-library` — trusted sources and security-specific safety boundaries.
- `research-library` — citation and evidence rules.
- `course-library` — learning-path and progress conventions.

Keep the generic capture, update, validation, and navigation rules in `knowledge-library`; do not duplicate them across packs. See [ROADMAP.md](ROADMAP.md).

## License

MIT. See [LICENSE](LICENSE).

## Obsidian compatibility

The skill supports a portable-first, **dual-link** model: ordinary relative Markdown links remain canonical, while an Obsidian library can add `[[wikilinks]]`, aliases, a unique landing note, and topic maps of content. See [Obsidian integration](skills/knowledge-library/references/obsidian-integration.md).

## Tool awareness

The skill can document installed and proposed tools before they are enabled. It records purpose, publisher, permissions, local data, network exposure, resource cost, update path, removal path, and real risks. See [Tool awareness](skills/knowledge-library/references/tool-awareness.md).
