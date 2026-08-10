# core/

The **pure engine**.

- `WHITELIST` — the machine-readable stdlib import allowlist (§2.5).
- `serialize.py` — core's own canonical encoder (§2.4), re-implemented under the
  whitelist and byte-for-byte equal to the `corpora/canon` reference, proven so by
  the serializer cross-check in the canonical-round-trip law.
- `state.py` — the immutable block-structured event log and integer cost accounting.
- `engine.py` — the generic interface (§7): `empty` / `make_engine` / `ingest` /
  `query` / `snapshot` / `restore` / `last_cost`.
- `layers/` — the per-layer engine code (below).

Non-negotiable, enforced by the `laws/` trials:

- **Purity** — every op is `op(state, input) -> (state', output)`; no hidden
  state, no input mutation, no globals.
- **No I/O, no wall clock, no randomness, no floats** (§2.2).
- **Import whitelist** — only the modules in `WHITELIST`, and `math` for integer
  use only (§2.5).
- **Layering** — `shell/` may import `core/`; **`core/` may NEVER import
  `shell/`** (§2.6). `core/` imports neither corpora nor trials.

`core/layers/` holds the per-layer engine code, added one layer at a time by
`ASCEND` moves. Old layers are frozen and never edited (§9). Six layers are
claimed — **L1 Retention**, **L2 Recall**, **L3 Forgetting**, **L4
Consolidation**, **L5 Prospection**, **L6 Meta-memory** — each with its own
`README-lN.md`; see `core/layers/README.md` for the index.

From Layer 6 the `confidence` field of the Answer (§7.2) is **scored** and no
longer decorative: `§3.4`'s calibration is dormant below it and binding from it,
so a confidence that is not an integer permille is a harness-level failure and
not a low score. `§4.2`'s provenance law is still dormant and binds at Layer 7.

> **Note added 2026-08-09 (`[L8] [PULSE]`).** Two sentences above stop holding,
> and the second of them is about a **law**, which is why this note exists at all
> rather than waiting for the move that owns the file.
>
> * *"Six layers are claimed"* — **eight** are: **L7 Generation**
>   (`BOUNDARY.log` line 46) and **L8 Self-description** (line 54), each with its
>   own `README-lN.md`. `core/layers/README.md` carries the index and is the
>   record; this paragraph's list is not.
> * *"`§4.2`'s provenance law is still dormant and binds at Layer 7"* — it is
>   **binding**, and has been since `[L7] [ASCEND]`. `§4.2.2` is the only clause
>   in the constitution that says of itself it **can never be un-bound**: from
>   Layer 7 every non-abstaining answer carries a valid provenance tag or scores
>   **0 regardless of whether its value is correct**. A `core/` index that reads
>   *dormant* about a law that binds is the one kind of staleness this directory
>   should not carry, and the enforcement is unaffected either way —
>   `laws/t_provenance_schema.py` has validated the schema since `[L0]` and is
>   **untouched**, which `R8` clause 5(c) makes a finding rather than an omission.
>
> Nothing else in this file moves: the whitelist, the purity, the layering rule
> and the Layer-6 confidence sentence are all exactly as written and all still
> true. Recorded under `R6` clause 3; no historical line rewritten, and no engine
> file, law, score or ratified number changes because of this note.

> **Note added 2026-08-10 (`[L9] [PULSE]`, the final PULSE) — the count reaches
> its last value.** The note above reads **eight**; **nine** are claimed, **L9
> Birth** (`BOUNDARY.log` line 60) joining the list with its own `README-l9.md`,
> and `core/layers/` now holds **nine** engine files against `§5`'s nine-row
> ladder. The count cannot move again: `BOUNDARY-HIGH.md §6.1`'s schedule ends
> with the Layer-9 arc and there is no `l10_`. The provenance sentence corrected
> above is unaffected — `§4.2` has been binding since `[L7] [ASCEND]` and Layer 9
> neither un-binds it nor adds a schema form, `laws/t_provenance_schema.py` being
> **untouched** through the whole Layer-9 arc, which `R10` clause 6(a) makes a
> finding rather than an omission. Recorded under `R6` clause 3; no historical
> line rewritten and nothing frozen touched.
