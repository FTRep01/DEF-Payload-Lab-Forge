# Contributing

Contributions should improve reproducibility, detection quality, testing, documentation, or safety.

Before opening a PR:

```bash
pytest -q
```

New generators must remain inert and deterministic where possible. Any new generator should include unit tests and documentation explaining its defensive use case.
