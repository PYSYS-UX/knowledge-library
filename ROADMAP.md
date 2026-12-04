# Roadmap

## v0.1 — Core library maintenance

- [x] Portable skill structure
- [x] Safe capture/update decision model
- [x] Topic-first navigation and separate learning paths
- [x] Templates and structural validation
- [ ] Test against several real libraries

## v0.2 — Library manifests

- Add an optional `library.yaml` contract for roots, allowed content types, source policy, and review cadence.
- Add a generated index with explicit user approval.

## v0.3 — Domain packs

Create small optional packs only where the workflow genuinely diverges:

- `security-library`: security sources, harm-aware content boundaries, review cadence.
- `research-library`: citation ledger, source freshness, evidence checks.
- `course-library`: learner progress, modules, and approved course records.

## Design rule

**One core skill; many optional domain packs.** A new skill is justified by a durable difference in workflow, not merely by a new subject folder.
