# `trials/inheritance/` — the layers below, re-asked of the engine above

**Debuted by `[L3] [ASCEND]` layer-4 consolidation, Stage B.** The class is
standing from that session forward: **every future ASCEND extends it**, and
nothing in it is ever removed.

## The charter, in one sentence

For each layer `N` being ascended to, the inheritance battery replays the
**ratified batteries of layers `1 … N−1`** against the *current* engine at
`layer_cap = N`, on **in-budget** substrates, and re-applies those layers' own
`§5` gates — so a new capability can never be bought with an old one.

## Why the §6 classes do not already cover this

`BOUNDARY.md §6` names six classes, and the gap between three of them is exactly
this one:

| class | what it proves | why it is not this |
|---|---|---|
| `ascension/` | layer `N` clears layer `N`'s gate | says nothing about layers below `N` |
| `humility/` | `make_engine(N−1)` cannot clear layer `N`'s gate | the *capped* engine, on the *new* battery — the opposite direction |
| `anchors/` | the older engines' exact behaviour never changed | replays through the **older adapters** (`anchors/l1.json` runs against `adapters/l1`), so a Layer-4 engine that lost `read_range` would leave every anchor green |

The hole is specific and it is not hypothetical: at Layer 3 the eviction path is
*allowed* to drop, at Layer 4 the consolidation path is *designed* to summarize.
An engine that folded in-budget episodes into a derived schema would score well
on its own layer's battery, keep every anchor green (those replay a different
program), and have silently repealed `§5 L1`'s `F = 1000`. Inheritance is the
trial that goes red for it.

## The rules of the class

1. **In-budget, always.** Each substrate is replayed at a cap that is a declared
   multiple of its own raw episodic footprint (`INBUDGET_MULTIPLE`), so no
   refusal, eviction or lossy answer can be blamed on the budget law. Pressure
   is the *other* classes' business. **No pressure, no excuse.**
2. **The frozen batteries, imported — never re-expressed.** The Layer-2 cue
   tasks are `_l2tasks`/`_l2score`, the Layer-3 tasks are `_l3tasks`/`_l3score`
   — the very modules the ascension and humility trials of those layers score
   with. Where a layer has no shared task module (Layer 1's verbs live in the
   frozen `ops/l1/t_verbs.py`, which speaks to `adapters/l1` directly), the
   battery is re-expressed against the generic interface and the file says so.
3. **The old gates, not new ones.** Every threshold this class applies is a
   ratified `§5` clause of an *older* layer, registered in
   `laws/t_rulings.py`'s `AUTHORIZED_GATES` against that clause. The class
   introduces no measure and no threshold of its own — where a layer's inherited
   claim is exactness rather than a threshold (nothing is under pressure, so
   everything must be recalled), it is asserted as an identity and not as a
   gate.
4. **Engine-gated until the layer's engine exists.** A battery for layer `N`
   skips until `trials/adapters/l<N>.py` exists, then holds forever. Each class
   directory also carries at least one **engine-free** trial asserting that the
   inherited batteries are the frozen ones, so the class cannot sit entirely
   skipped while quietly pointing at a softer substrate.

## Its constitutional standing, stated plainly

`§6` enumerates six trial classes and does not forbid a seventh; `§9.1` reserves
one move per session and `§9.2` forbids editing frozen artifacts, neither of
which this class touches. It adds trials, and additive trials are in-session
authority — no ruling is needed for a class that applies only thresholds a
ruling or the constitution has already authorized, and `laws/t_rulings.py`
enforces exactly that: a gate constant here without a §5 clause behind it is a
red suite.

If a future session comes to believe the class needs constitutional standing of
its own, the procedure is `CLAUDE.md §5` — log the objection and stop. It is not
to be quietly deleted; a deleted inheritance battery is indistinguishable from a
passed one.

## Contents

| path | layer | contents |
|---|---|---|
| `l4/t_inheritance.py` | Layer 4 | the Layer-1 verbs, the Layer-2 cue battery and the Layer-3 retention battery at `layer_cap = 4`, in budget — **engaged at Stage C and green**: the consolidation engine returns byte-exact events, clears `cue-C ≥ 900` / `F ≥ 950`, and recalls both frozen pressure streams at `weighted-C = unweighted-C = 1000` when nothing forces a drop — plus the engine-free wiring check |
| `l5/t_inheritance.py` | Layer 5 | the same three batteries at `layer_cap = 5`, **plus the Layer-4 consolidation battery** on `corpora/l4stream` in budget, where `§5 L4`'s `C ≥ 850` and reconstruction `F ≥ 900` become identities (`1000 / 1000`, `wrong = 0`, `fabricated = 0`) — **engaged at Stage C and green**, plus the engine-free wiring check. The Layer-4 row is the one prospection could actually break: a pending set, an evaluator on the write path and the engine's own emitted events compete for the same cells as the interval table, and the cheapest way to buy room for them is a lossier derived view, which `§5 L5`'s four firing clauses would never notice. `footprint ≤ 250` is deliberately **not** re-applied — it is a claim about compression under pressure, and this class is defined by there being none |
| `l6/t_inheritance.py` | Layer 6 | the same four batteries at `layer_cap = 6`, **plus the Layer-5 prospection battery** on `corpora/l5stream` in budget, where `§5 L5`'s four exactness clauses stay identities and its one graded clause (`F ≥ 980`) becomes one at 1000 — **engine-gated until Stage C**, plus the engine-free wiring check. Intentions must still fire **exactly once** under a cap-6 engine: a confidence model is state (`ATTAINABILITY-B.md §3.2` prices it at 18 cells) competing with a pending set and a fired ledger that `README-l5 §0.1` puts outside every eviction phase on purpose, and **nothing in `ascension/l6` scores a firing** — so this is the only place an engine that paid for its calibration out of prospection goes red. The identities were verified attainable before being frozen, by measuring `adapters/l5` at the same in-budget cap. No calibration clause is inherited and none could be: `§3.4` is dormant *below* Layer 6, so there is no older layer's calibration gate to re-apply, and inventing one would be the class introducing a measure of its own |
| `l7/t_inheritance.py` | Layer 7 | the same five batteries at `layer_cap = 7`, **plus the Layer-6 calibration battery** on `corpora/l6batteryb` — the artifact `R7` clause 1 binds that gate to — at `§5 L6`'s own ratified numbers (`Brier ≤ 40`, `ECE ≤ 30`, `AUROC ≥ 900`, `F ≥ 950`, `B = 1000`), **engine-gated until Stage C**, plus the engine-free wiring check. It is the **first inherited row whose clauses are thresholds and not in-budget identities**: the forcing region makes the engine wrong exactly 100 times *by theorem* (`R7` clause 3(b)) whatever the budget, so no cap turns those numbers into identities the way it does for retention, reconstruction and firing — the class's rule 3 read in the direction it is less often read, *the old gates, not new ones*. It is also the row generation could actually break, and the mechanism is named rather than assumed: `README-l6 §4` records that a generated item has no chain, no distinct-value count and no set-once status, so a Layer-6 `confidence_for` falls through to `CERTAIN` on it — *"the first thing a Layer-7 engine must replace"* — and an engine that replaced it by widening the tie reading would move confidences on chains that have nothing to do with generation. `ascension/l7` scores `ECE` and nothing else of `§3.4`'s triple, so **this row is the only place the ranking is still asked for**. No `§5 L7` clause appears in the file: the three capability ratios whose denominators `R8` clause 3 had to bind are nowhere in it, an inherited battery that scored one being the class introducing a measure of its own |
| `l8/t_inheritance.py` | Layer 8 | the same six batteries at `layer_cap = 8`, **plus the Layer-7 generation battery** on `corpora/l7compose` — the artifact `R8` clause 1 binds that gate to — at `§5 L7`'s own ratified clauses (`validity = novelty = tagging = 1000` on the denominators `R8` clause 3 binds, `promotion = 0` at every rung of the three-generation ladder, `F ≥ 950`, `ECE ≤ 40`, `B = 1000`), **engine-gated until Stage C**, plus the engine-free wiring check. It is the row a Layer-8 engine could actually break, and `R9` clause 5 is why: **a self-description IS `generated`** for promotion purposes — composed content *about* the store, neither `recall` nor exactly `derive` — so a Layer-8 engine owes a lineage marking its predecessor did not, on machinery `§5 L7` already gates, and `R9`'s own Stage-A evidence measured the frozen Layer-7 ledger **blind** to a re-ingested self-description (`own_generation` `False`, `lineage_of` `None`, ledger empty), which is `§5 L9`'s capital crime committed against itself. `R9` clause 5 also carries the constraint on clause **shape** forward — no Layer-8 clause may cite novelty in `§5 L7`'s byte-comparison-against-the-store form — and that binds the Layer-8 gate **without** relaxing this clause, which is inherited exactly as `§5 L7` states it. No Layer-8 clause appears in the file: `groundedness` and the capability quantity, whose denominators `R8` clause 3 and `R9` clause 2 had to bind, are nowhere in it |

> **Note added 2026-08-02 (`[L6] [ASCEND]`, Layer-6 Stage C).** `l6/`'s six
> engine-gated trials are flipped and green at `layer_cap = 6`, the Layer-5 row
> included: `precision = recall = 1000`, `dup-fire = miss = 0`, `F = 1000`,
> `refused = 0`, and `next_t` accounting for the engine's own firings. The row
> the class added at this layer is green for a **structural** reason rather than
> a lucky one — the 18 cells `ATTAINABILITY-B.md §3.2` priced were a ceiling on
> where the reading could live, and the reading lives one step earlier: `L6State`
> adds no field to the frozen `L5State`, so the confidence model costs **0** and
> can compete with nothing. An engine that had paid for calibration out of
> prospection would have been caught here; this one had nothing to pay with.

> **Note added 2026-08-03 (`[L6] [ASCEND]`, Layer-7 Stage B).** The class now carries **six layers of history per replay**, and it is worth stating because it is what the rows silently stand on: the Layer-3 rows run above an aggregated forgetting record, the Layer-4 rows above an interval table and a demotion counter, the **Layer-5 rows above a two-tier prospection ledger** — a pending set and a fired ledger, both outside every eviction phase on purpose — and the **Layer-6 rows above a zero-state confidence view**, a model that adds no field to the state it reads (`README-l6 §0`). A Layer-7 engine inherits all of it at once, and a lineage ledger (`ATTAINABILITY.md §7` prices it at 320 cells) is new state beside all of it. Every row in `l7/` is one of those histories being asked to still be true. The whole cap-7 class was verified attainable before being frozen, by running it against a mock `§7` engine in the scratchpad — the Layer-5 and Layer-6 Stage-B discipline, repeated.

> **Note added 2026-08-03 (`[L7] [ASCEND]`, Layer-7 Stages C+D+E).** The `l7/`
> rows are flipped and green at `layer_cap = 7`, including the **Layer-6
> calibration row** the note above calls the one generation could actually break:
> `Brier 23 / ECE 0 / AUROC 976 / F 955` on `corpora/l6batteryb`, unchanged from
> what the Layer-6 engine measures there. It is green for a **structural** reason
> and not a lucky one — the Layer-7 engine replaced no confidence
> (`README-l6 §4`'s `CERTAIN`-by-fall-through residual is named OPEN rather than
> closed, because on `corpora/l7compose` composition is deterministic and correct
> so `1000‰` on a composed item *is* right), and its one new field, the lineage
> ledger, costs **0 cells** on any stream with no composition in it, so it never
> competed with the pending set and the fired ledger for room.

> **Note added 2026-08-08 (`[L7] [ASCEND]`, Layer-8 Stage B).** The class now
> carries **seven layers of history per replay**, and the sentence the note above
> ends on is where it stops holding: the Layer-3 rows run above an aggregated
> forgetting record, the Layer-4 rows above an interval table and a demotion
> counter, the Layer-5 rows above a **two-tier prospection ledger**, the Layer-6
> rows above a **zero-state confidence view**, and the **Layer-7 rows above a
> lineage ledger** written by `ingest` because `query` is pure, itself outside
> every eviction phase (`README-l7 §1.5`). A Layer-8 engine inherits all of it at
> once, and whatever it must hold in order to describe itself is new state beside
> all of it — `BOUNDARY-HIGH.md §5.2` settles only that anything it holds must be
> written by `ingest`, for the same reason `promotion = 0` forced the lineage
> ledger onto that path one layer down. That is why `l8/` is the file that would
> notice a self-description paid for out of a lower layer, and why its Layer-7 row
> is the one this layer could break. The whole cap-8 class was verified attainable
> before being frozen, by running it against a mock `§7` engine in the scratchpad
> — the Layer-5, Layer-6 and Layer-7 Stage-B discipline, repeated.

> **Note added 2026-08-09 (`[L8] [ASCEND]`, Layer-8 Stages C+D+E).** All eight
> engine-gated skips of `inheritance/l8` are flipped and passing at cap 8,
> including the **Layer-7 row that was the one this layer could actually break**:
> `§5 L7`'s own gate on `corpora/l7compose`, at `validity = novelty = tagging =
> 1000` on `R8` clause 3's denominators, `promotion = 0` at every rung of the
> three-generation ladder, `F ≥ 950`, `ECE ≤ 40` and `B = 1000`. It is green for a
> STRUCTURAL reason and not a lucky one: the Layer-8 engine's census is a **view**
> that costs no cell, and the one field it adds is empty on every stream carrying
> no claim about a store — which is every frozen corpus, asserted as a theorem
> over the registry's own bytes in `ops/l8/t_l8_composition.py`. So nothing was
> paid for out of a lower layer, and `anchors/l8.json` pins that as a negative
> against `anchors/l7.json`'s own frozen figures.

> **Note added 2026-08-09 (`[L8] [ASCEND]`, Layer-9 Stage B — the class's LAST
> extension).** `inheritance/l9/` is born with **eight rows**, one per claimed
> layer below it, and there will be no ninth: `§5`'s ladder has nine rows and this
> class re-applies the gates of the layers *below* the current one. Engine-gated
> until Stage C, plus the class's engine-free wiring check, which is green today.
>
> The **Layer-8 row is the new one and it is the one this layer could break**.
> `R10` clause 4 rules an emission `generated` and puts its marker in engine state
> keyed by `t`, so a Layer-9 engine owes a ledger its predecessor did not, and
> every cell it takes is one the interval table, the two prospection tiers, the
> lineage ledger and the `described` ledger were already competing for —
> `coverage ≥ 450` and `F ≥ 650` are where an engine that paid for its emission
> machinery out of introspection dies.
>
> **It is replayed at its DECLARED cap and not in budget**, which is this class's
> one declared exception and is a ruling's doing rather than a preference. Every
> other row inherits a `§5` clause, and `§5` states its numbers without a
> substrate, so the class supplies the most generous cap it can and reads a
> shortfall as a regression. `§5` states **no Layer-8 threshold at all**: that
> gate's whole authority is `R9`, clause 1 binds it *at the declared substrate
> configuration*, and clause 6 rules the properties it needs to be properties of
> the `(artifact, engine, cap)` **triple**. Measured on the frozen Layer-8 engine,
> the generous cap is the **looser** ruler and not the stricter one — `coverage
> 473` / `F_core 662` in budget against `514` / `711` at the declared cap.
>
> **And Layer 8's REFUSED cell is asserted as a refusal, never as a number.** `R9`
> clause 3 refuses that layer's calibration cell and forbids any Layer-8 clause to
> cite `AUROC`, so the row gates five quantities and none is a `§3.4` one: `ECE` is
> computed and **reported ungated**, and `AUROC` is asserted `n/a` as the refusal's
> own ground rather than compared against anything. The **Layer-6 row stays the
> ranking question's only home in the file**, asserted by an `ast` scan of the file
> itself: `GATE_L6_AUROC` is the one `AUROC` constant in it, and a second would be
> a calibration clause arriving at a layer that refused one. The Layer-8 numbers
> are **imported** from `trials/_l8tasks.py` and never copied, because `§5` states
> none and `R9`'s Enforcement gives them one home.

> **Note added 2026-08-10 (`[L9] [ASCEND]`, Layer-9 Stages C+D+E — the class's last
> engagement, and a DEFECT it found).** `inheritance/l9`'s eight rows are engaged
> and green at cap 9: Layers 1–7 in budget (no pressure, no excuse) and the
> Layer-8 row at its declared cap, with `§5 L7`'s own gate on `corpora/l7compose`
> and `R9` clause 2's five on `corpora/l8describe` both holding on an engine that
> added a ledger neither of them knew about. Layer 8's **refused** cell is
> asserted as a refusal and never as a number.
>
> **And the class found the one defect this arc had.** Six rows passed the engine
> to their scorers under the bare name `l8`, carried over unrenamed from
> `inheritance/l8`, whose local for the engine under test *is* `l8`. Every one of
> those trials calls `_engine()` on its first line, so until the adapter existed
> each raised `SkipTrial` **before** its body ran and the `NameError` could not
> fire — **the standing checkpoint *humility green + ascension skipped* is, for
> this class, also *inheritance unexecuted***. The repair was thirteen
> `ast`-located Name loads and nothing else moved; the file's own note of
> 2026-08-10 records it and
> `ops/l9/t_l9_emission.py::trial_the_inheritance_battery_binds_only_the_engine_under_test`
> makes it un-widenable. **A future ladder should validate this class against a
> mock at its own Stage B**, as the ascension battery already is.
