# Two example problems, simpler than the benchmark

These two problems were **removed** from the benchmark because Claude Opus 5.5 solved them without help (37 and 9 minutes). They show the kind of problems we use, not their difficulty. The 17 real problems stay private.

**Spoiler:** `verify_examples.py` contains the hidden idea of both problems. Read the statements first if you want to try them.

| Folder | Problem | Id in the report |
|---|---|---|
| `shepherdess/` | A shepherdess's notebook | `A45-12` |
| `token/` | The token and the relays | `A45-09` |

Check that both ideas work, using only the public files (Python 3.9 or later, `numpy`):

```bash
python3 verify_examples.py
```

Expected result: 97.3% of 300 hidden evenings for the shepherdess (14.7% with her position on the plain), and all 2,500 records explained for the token.
