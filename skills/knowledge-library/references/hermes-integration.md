# Hermes Integration

## Add the published skill without losing existing skills

1. Read the effective configuration first:

```bash
hermes config get skills.external_dirs
hermes config get skills.auto_load
```

2. Build a complete replacement array that retains every existing directory and adds the repository’s `skills/` directory:

```bash
hermes config set skills.external_dirs '[
  "<existing-skill-directory>",
  "/path/to/knowledge-library/skills"
]'
```

3. If automatic capture is wanted, retain the existing auto-loaded names and add `knowledge-library`:

```bash
hermes config set skills.auto_load '["<existing-skill>", "knowledge-library"]'
```

4. Verify both settings, then start a new session because auto-loaded skills are resolved when a session begins:

```bash
hermes config get skills.external_dirs
hermes config get skills.auto_load
hermes skills list
```

## Pitfall

Read the current list before setting either array — `hermes config set` replaces the array value, so writing only the new path or skill name disconnects previously configured entries.
