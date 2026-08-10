# core/layers/

Per-layer engine code, one module per claimed layer (`l1_retention.py`, …), each
with its own `README-lN.md`. A layer is laid down by the `FORGE` that first
builds it and claimed by the `ASCEND` that clears its gate.

Claimed layers:
- **Layer 1 — Retention** — `l1_retention.py` (`README-l1.md`). The honest floor:
  write / read-by-time / read_range / snapshot / restore, budget law binding.
- **Layer 2 — Recall** — `l2_recall.py` (`README-l2.md`). Associative
  `recall(cue)` via a deterministic index (field-qualified atoms, id-anchored
  n-grams, MinHash) that lives in state and counts against budget. Built on the
  frozen Layer-1 primitives; edits none of them.
- **Layer 3 — Forgetting** — `l3_forgetting.py` (`README-l3.md`). Principled
  eviction under 10× pressure: an exact ACT-R base-level importance ordering
  (grammar weight × distinct-reference count × harmonic logical-`t` recency), a
  total tie-break, a single-posting handle index, and an aggregated per-`t`-range
  forgetting record — all inside a budget the state-composition arithmetic of
  `README-l3.md §0` fixed before the code was written. Built on the frozen
  Layer-1 primitives; edits none of them, and does not edit Layer 2.
- **Layer 4 — Consolidation** — `l4_consolidation.py` (`README-l4.md`).
  Episodic→semantic derived schemas with reconstruction: every event is folded at
  the door into an interval chain (when it supersedes something) or a typed row
  against a learned shape (when it does not), and only if the fold **inverts** to
  the byte-exact payload; the episode is then released — *demotion*, GAPMAP S4
  form B, the debt `README-l3 §0.4` recorded — so at a quarter of the raw
  episodic footprint the whole semantic battery is answered exactly and
  reconstruction still returns 19 286 of 20 000 events. Built on the frozen
  Layer-1 primitives and the frozen Layer-3 eviction law; edits neither, and
  `make_engine(3)` **is** the Layer-3 engine (§7.4).
- **Layer 5 — Prospection** — `l5_prospection.py` (`README-l5.md`). The first
  capability that is not a fold over the past: an intention arrives as an
  ingested payload under a declared reading of the frozen grammar, is armed only
  if its condition is **readable** and its payload **inverts**, and is evaluated
  against every later event — firing **exactly once**, emitting the intended
  payload at a logical time of its own (`R6` clause 2: one caller `ingest`
  advances `next_t` by `1 + f`). The pending set and the fired ledger are outside
  every eviction phase, because `miss = 0` and `dup-fire = 0` are identities;
  what gives way is the episodic tier, and the promise's own episode is booked as
  a loss the moment firing makes it unregenerable. `L5State` is a **subclass** of
  the frozen `L4State`, so Layer 4 is inherited rather than re-implemented, and
  `make_engine(4)` **is** the Layer-4 engine (§7.4).

- **Layer 6 — Meta-memory** — `l6_meta_memory.py` (`README-l6.md`). The first
  layer whose engine is **wrong on purpose** — wrong exactly where a theorem
  forces it, with a confidence that says so beforehand. It answers exactly what
  Layer 5 answered (`§5 L6` asks for *"confidence permille from structural
  evidence"* — a confidence model, not a second reader) and attaches one integer:
  `permille(1/d)` where a **declared set-once key**'s chain holds `d` mutually
  exclusive claimants for a slot that admits one, `1000` everywhere else. `L6State`
  adds **no field** to the frozen `L5State` — `§5.1 L6`'s *"derives confidence
  from existing state"* taken literally, so the canonical body is Layer 5's in
  every branch but the recorded `layer_cap` — and the whole model is two folds
  over the interval table Layer 4 already carries, plus the `damaged` flag it
  already sets, so it spends 0 cells against the 18 `ATTAINABILITY-B.md §3.2`
  priced. `make_engine(5)` **is** the Layer-5 engine (§7.4), and measures
  `AUROC 500` exactly against a ceiling of 600, because a constant confidence
  ranks nothing.

Once a layer is claimed its code is **frozen**: it is never edited (§9). A newer
layer builds on the frozen layers beneath it.

Per `CLAUDE.md §1`, every session reads the most recent layer's README
(currently `README-l7.md`) before acting.

> **Note added 2026-08-09 (`[L8] [PULSE]`).** *"currently `README-l7.md`"* is
> where the sentence above stops holding: Layer 8 was claimed at `[L8] [ASCEND]`
> (`BOUNDARY.log` line 54) and the most recent layer's README is
> **`README-l8.md`**, whose own section stands directly below this one. This is
> the only parenthetical in the repository that a reader following `CLAUDE.md §1`
> is sent to *before* they can know it is stale, which is why it is corrected
> here rather than left for the move that owns the file. `CLAUDE.md §1.3` states
> the rule that governs either way — *the highest-numbered layer under
> `core/layers/`* — so the rule was never wrong and only its worked example was.
> Recorded under `R6` clause 3; no historical line rewritten.

> **Note added 2026-08-10 (`[L9] [PULSE]`, the final PULSE) — and this is the
> last time this note is owed.** The note directly above says **`README-l8.md`**;
> the most recent layer's README is now **`README-l9.md`**, Layer 9 having been
> claimed at `[L9] [ASCEND]` (`BOUNDARY.log` line 60). `§5`'s ladder has nine
> rows and `BOUNDARY-HIGH.md §6.1`'s schedule ends with the Layer-9 arc, so
> **there is no tenth layer to date this parenthetical again** — the worked
> example is now permanently correct, which is a thing no earlier session could
> have written. `CLAUDE.md §1.3`'s rule is unchanged and still governs either
> way. Recorded under `R6` clause 3; no historical line rewritten and nothing
> frozen touched.

- **Layer 7 — Generation** — `l7_generation.py` (`README-l7.md`). The first layer
  that returns an item **the store never held**, and the first that has to say so
  about itself. `generate(cue)` is a `query` **op** and not a fourth verb (`§7.1`
  declares three; `R8` clause 2), and its `Answer` is the only one that carries a
  `lineage` field — a property of the **item** (`observed` / `generated`),
  orthogonal to `§4.2.3`'s closed four `kind`s, which say how an answer reached
  the caller (`R8` clause 4). Composition is a **second declared reading** of the
  frozen grammar beside `ASSERTION_FORMS`, because `part` and `profile` have no
  Layer-4 facet: the layer below can hold those events and cannot read them.
  `L7State` adds **one** field to the frozen `L6State` — a lineage ledger of 2
  cells an entry, written by `ingest` because `§7.1` makes `query` pure, so an
  engine can only record what it **received** and never what it answered — priced
  by name at `ATTAINABILITY.md §7`'s 320 cells and costing **0** on any stream
  with no composition in it. The ledger is outside every eviction phase, for
  `README-l5 §0.1`'s reason applied one tier on: an entry an engine dropped is a
  generation it could promote. `make_engine(6)` **is** the Layer-6 engine (§7.4),
  and measures the `§5 L7` conjunction at **0 of 160** — absent generativity, the
  fourth kind of impossibility in the ladder.

- **Layer 8 — Self-description** — `l8_self_description.py` (`README-l8.md`). The
  first layer whose **subject** is the state itself rather than the stream: every
  verb below takes the state as its MEDIUM and returns a fact about what the
  caller wrote, and `§5 L8`'s questions take the STATE as their SUBJECT.
  Introspection is a `query` **op** and not a fourth verb — `BOUNDARY-HIGH.md
  §5.2` RATIFIES it, for the fourth time by the same argument after `intend`
  (`R6` clause 2) and `generate` (`R8` clause 2) — so Layer 8 adds no verb and
  adds a class of query it can answer, and *the verb is not the vocabulary*.
  **The capability is a VIEW and costs no cell** (`README-l6 §0`'s shape): every
  census is a fold over state the engine already pays for, recomputed on every
  read and thrown away, because a stored census would be a claim about a state
  the engine has since left. **The obligation is a LEDGER and costs one cell an
  entry** (`README-l7 §0`'s shape, for a different clause): `R9` clause 5 rules a
  self-description `generated`, so `§5 L7`'s `promotion = 0` reaches a
  re-ingested one and the marker is written by `ingest` — 0 cells on any stream
  carrying no claim about a store, which is every frozen corpus. A
  self-descriptive `Answer` carries a `§4.2` tag under `R9` clause 4's reading
  (B) (`kind = "aggregate"`, support the `t`s the fold read) **and** `generated`
  lineage beside it; the two claims are orthogonal. `make_engine(7)` **is** the
  Layer-7 engine (§7.4) and measures the `R9` clause 2 capability quantity at
  **0 of 74** — absent self-reference, the fifth kind of impossibility in the
  ladder.

- **Layer 9 — Birth** — `l9_birth.py` (`README-l9.md`). The last row `§5` has,
  and the first whose **answer is not a fact**: `§5 L9` asks for *"a functioning
  L1 successor from the self-model alone"*, so the value an emission carries is a
  **machine**, judged three fields deep by what it does. The emission is a
  `query` **op** and not a fourth verb — `BOUNDARY-HIGH.md §5.2` ratifies it BY
  NAME, the **fifth** ratification of one argument after `intend` (`R6` clause
  2), `generate` (`R8` clause 2) and introspection twice — so Layer 9 adds no
  verb either. **The capability is a VIEW and costs no cell**, and at this layer
  that is RULED rather than chosen: `R10` clause 6(b) settles *"from the
  self-model alone"* in favour of a view **from measurement**, because a
  materialized specification goes stale on the very next write (`reach`
  1 388 → 1 386, *downward*, since the write evicts to pay for itself). **The
  obligation is a LEDGER and costs one cell an entry** (`README-l7 §0`'s shape
  for a third clause): `R10` clause 4 rules an emission `generated`, so `§5 L7`'s
  `promotion = 0` reaches a re-ingested one and the marker is written by
  `ingest` — 0 cells on any stream carrying no claim about a successor, which is
  every frozen corpus. An emission's `Answer` carries three orthogonal things: the
  **pair** (`spec`, `codec`), a `§4.2` tag under `R10` clause 6(a)'s reading (B)
  (`kind = "aggregate"`, support the `t`s the fold read), and `generated`
  lineage. `make_engine(8)` **is** the Layer-8 engine (§7.4) and measures the
  `R10` clause 2 capability quantity at **0 of 6** — absent instantiation, the
  sixth kind of impossibility and the last the ladder will name. **The gate is
  ONE CLAUSE WIDE**: conformance, tagging, lineage and `B` are attained for free
  by anything that emits a functioning Layer-1 engine, so emission groundedness
  carries the whole discriminating burden — 375 permille of daylight over the
  strongest baseline, plus the varying-core theorem that bounds the family it
  belongs to at 583.
