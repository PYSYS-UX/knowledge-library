# Install Knowledge Library

This repository publishes one portable Agent Skill. Keep the full `skills/knowledge-library/` directory together: it contains linked references, templates, and a validation script.

## Get the repository

```bash
git clone https://github.com/PYSYS-UX/knowledge-library.git
cd knowledge-library
```

Keep the clone and run `git pull` to receive future updates.

## Hermes Agent

Add this repository’s `skills/` directory as an external skill directory. It will then appear as `/knowledge-library` and can be discovered by matching requests.

```bash
hermes config set skills.external_dirs '[
  "/path/to/knowledge-library/skills"
]'
```

> [!WARNING]
> If you already use external skill directories, include their existing paths in the array. Do not overwrite them accidentally.

### Optional: automatic knowledge capture

To make the skill available at the start of every **new** conversation, add it to `skills.auto_load`:

```bash
hermes config set skills.auto_load '["knowledge-library"]'
```

If you already auto-load skills, include those names in the array as well. Configuration is profile-scoped and takes effect in a new session.

## Other agents

Copy or symlink the whole `skills/knowledge-library/` directory into the agent’s supported skills folder. The exact invocation syntax varies by agent, but the skill folder is portable Markdown.

## Verify

```bash
python skills/knowledge-library/scripts/validate_library.py /path/to/a/library
```
