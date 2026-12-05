# Project Rules (dl-pm-lab)

1. **Decision-gated workflow:** Every build node in `docs/graph/graph.md` depends on upstream product decisions in `decisions/product.toml`. Do not bypass `TBD` gates.
2. **Harness lifecycle:**
   - Start a node with `python harness/node_start.py <NODE> --mark-building`.
   - Verify with `python harness/node_converge.py <NODE>`.
   - Complete with `python harness/node_done.py <NODE>`.
3. **Code quality:** All Python code must pass `ruff check .` and `pytest` via `harness/due_tests.py`.
4. **Records:** Every completed node must have a `[<NODE>]` entry in `changelog.md`.
