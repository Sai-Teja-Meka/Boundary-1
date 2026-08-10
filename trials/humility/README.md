# trials/humility/

Humility is a **trial class**, not an abstention gimmick. For each layer `N`, the
humility trial takes **layer `N`'s own ascension tasks** and runs them, through
the same generic interface (`trials/adapters/INTERFACE.md`), against
**`make_engine(layer_cap = N−1)`** — the engine built with capability capped one
layer below.

It asserts the capped engine's scores are **at or below** the layer's declared
**humility failure ceiling** (`BOUNDARY.md §5`). This proves the ascension gate is
**load-bearing**: it cannot be cleared by the previous layer's capability alone.
If a `layer_cap = N−1` engine could pass layer `N`'s tasks, the gate would be
measuring nothing.

**Every humility trial ships an `IMPOSSIBILITY.md`** giving a *structural*
argument (not an empirical observation) for why the capped engine cannot exceed
the ceiling.

The per-layer fabrication ceiling of earlier drafts is **not** a constitutional
measure; it survives only as a component of the abstention-aware scoring
(`§3.0`) that Layer 6+ calibration relies on.

Populated alongside ascension trials, one layer at a time. Present:

- `l2/t_recall.py` + `l2/IMPOSSIBILITY.md` — the capped `layer_cap = 1` engine
  against Layer 2's cue tasks (ceiling: cue-C ≤ 100).
- `l3/t_forgetting.py` + `l3/IMPOSSIBILITY.md` — the capped `layer_cap = 2` engine
  against Layer 3's pressure tasks (ceiling: weighted-C ≤ 300).
- `l4/t_consolidation.py` + `l4/IMPOSSIBILITY.md` — the capped `layer_cap = 3`
  engine against Layer 4's Q1–Q4 battery at footprint 250‰ (ceiling:
  reconstruction F ≤ 400). Measured **0 / 302** where the ceiling allows 400 and
  the gate demands `C ≥ 850`, `F ≥ 900`. Its `IMPOSSIBILITY.md` is the first to
  carry an **information-theoretic** argument beside the behavioral one: the
  frozen Layer-3 `l4-seam` strain witnesses two streams differing only in
  evicted content producing byte-identical states, so thousands of evicted
  payloads map into a ≤ 35-cell aggregate record and reconstruction over the
  evicted set is unanswerable by pigeonhole — not merely unaffordable. §4 of
  that document records where each number was measured, including the one
  whole-stream run the suite does not carry and why.

- `l5/t_prospection.py` + `l5/IMPOSSIBILITY.md` — the capped `layer_cap = 4`
  engine against Layer 5's own P1/P2 battery (ceiling: `trigger-recall ≤ 50`).
  Measured **0**, on the whole 20 000-event stream through the generic interface
  — no prefix ladder is declared or needed, the capped engine here being the
  frozen Layer-4 one rather than Layer 3's `O(retained)` eviction path. Its
  `IMPOSSIBILITY.md` argues an **absence of machinery** rather than an absence of
  information, and says so: the `l4` pigeonhole is *not* borrowed, because in
  budget the capped engine holds all 945 intentions byte-exact and still scores
  0. The sharpest form is read off `§1.3` alone — a firing consumes a logical
  `t`, so an engine that fired anything ends past the caller stream, and this one
  ends exactly on it. **The corpus (`corpora/l5stream`) is PENDING**: no ruling
  binds it to the humility side any more than to the ascension side, and
  `ascension/l5/RULING-R6-DRAFT.md` clause 1 asks for both bindings together.

  > **Note added 2026-07-31 (`[L4] [RULING]`).** No longer pending: `R6` clause 1
  > is ratified and **binds `corpora/l5stream` to this ceiling and to the
  > ascension gate in one clause**, for exactly the reason the sentence above
  > gives. The measurement does not move — `trigger-recall` **0** against a
  > ceiling of 50 — and both conditions of `IMPOSSIBILITY.md §3` (945 of 945
  > intentions held in budget, 30 of 945 at the ratified cap, 0 either way) are
  > carried into R6's Stage-B evidence.

  > **Note added 2026-08-01 (`[L5] [ASCEND]`, Stage C).** The engine-gated §7.4
  > confirmation is now engaged and green: `make_engine(4)` built from the
  > **Layer-5** engine measures what `make_engine(4)` built from the Layer-4
  > engine measures, field for field — and by construction rather than by
  > imitation, since `l5_prospection.new_state` returns the frozen Layer-4 state
  > below its own layer. The ceiling does not move: **0** against 50.

- `l6/t_meta_memory.py` + `l6/IMPOSSIBILITY.md` — the capped `layer_cap = 5`
  engine against Layer 6's own battery on `corpora/l6batteryb` (ceiling:
  `AUROC ≤ 600`). Measured **500** against a gate of 900 — *neither breached nor
  vacuous*, and sat at from below by arithmetic rather than approached: `AUROC`
  is a ranking statistic and a constant confidence ranks nothing, so every
  correct×incorrect pair ties, ties count ½, and the value is exactly `1/2`. The
  artifact is bound to this ceiling **and** to the ascension gate by one clause,
  `BOUNDARY-RULINGS.md R7` clause 1, for `R6` clause 1's reason.

  Two things this one settles that earlier layers could leave alone. First,
  `§5.1 L6`'s *"the harness scores it confident-by-default"* needs **no
  convention**: the frozen Layer-5 engine emits `{0, 1000}` through `§7.2`
  itself, so the harness reads the engine's own field and supplies nothing — the
  `[L5] [PULSE]` pre-read flagged that sentence as the half of its prediction
  most likely to be wrong, and the measurement is what answers it. Second, the
  ceiling is not vacuous, which `README-l5 §4` said the battery would have to
  buy: *"the Layer-6 humility battery needs a query class this engine gets
  wrong."* The forcing region is that class, and the capped engine errs on
  exactly one member of every one of its 100 mirror pairs **for any reading of
  the frozen bytes**, which is why `R7` demoted round 1's artifact and bound
  this one. Its `IMPOSSIBILITY.md` argues the **third** kind of impossibility in
  the ladder — neither `l4`'s pigeonhole (information) nor `l5`'s absence of
  machinery: the capped engine holds both halves of every tie and answers all
  200 forcing queries, and what it lacks is a **ranking**. *Confidence emitted is
  not confidence calibrated; that is the layer.* It clears two of the five
  clauses (`F 955`, `B 1000`) and fails three, and `§3.0` cannot see the
  difference, being confidence-blind.

**Layer 1 has no humility trial** and never will: it is the floor, so there is no
lower layer to cap against. Its null-engine (`layer_cap = 0`) baseline lives in
`trials/ops/l1/t_capped0_baseline.py` as a sanity check (§5 L1, §6).

> **Note added 2026-08-02 (`[L6] [ASCEND]`, Layer-6 Stage C).** The engine-gated
> confirmation in `l6/t_meta_memory.py` — `make_engine(5)` built from the
> **Layer-6** engine — is flipped and green, and it measures what
> `make_engine(5)` built from the Layer-5 engine measures, field for field
> (`Brier 1/22 → 45`, `ECE 1/22 → 45`, `AUROC 1/2 → 500`, `F_core 21/22 → 955`,
> `A 2200 / n_pos 2100 / n_neg 100`), with the confidence vocabulary still the
> constant pair `{0, 1000}`. That last one is the check a Layer-6 engine is most
> likely to fail by accident and it holds by construction rather than by
> imitation: `l6_meta_memory.new_state` returns the **frozen Layer-5 state**
> below its own layer, so the capped engine is the prospection engine and has no
> confidence model to leak.

> **Note added 2026-08-03 (`[L6] [ASCEND]`, Layer-7 Stage B).** The class gains
> `l7/t_generation.py` + `l7/IMPOSSIBILITY.md` — the capped `layer_cap = 6`
> Meta-memory engine run through Layer 7's own battery (`_l7score` over
> `corpora/l7compose`, the artifact `R8` clause 1 binds **both** sides of that
> gate to) against `§5 L7`'s ceiling of capped `(novel ∧ valid ∧ tagged) ≤ 50`.
> **GREEN this session against `adapters/l6`**, with the `§7.4` confirmation
> engine-gated until Stage C.
>
> Two things are new in kind here. First, **the measure had to be DEFINED before
> it could be applied**: the conjunction appears nowhere in the ascension gate,
> which states its three conjuncts separately and each as an identity — the first
> break in a pattern every previous layer keeps — so `R8` clause 7 rules it a
> per-item conjunction over the artifact's **declared** generation-required
> class, denominator the whole 160 so no engine can empty it. The capped engine
> measures **0**, by arithmetic rather than by margin, and the 50 permille is
> **read** rather than reported: eight items of slack for a partially capable
> engine `§7.4` does not produce. Second, **three of the seven clauses are TIED
> and three are DISQUALIFIED**: `validity`, `novelty` and `tagging` report `n/a`
> on empty denominators, which `R8` clause 3(c) rules a disqualification and not
> an excuse — `autopsy/writ`'s null-exemption met head-on — while `promotion`,
> `B` and `ECE` are tied and only `F` is failed, at 883 against 950. Its
> `IMPOSSIBILITY.md` argues the **fourth** kind of impossibility in the ladder,
> after `l4`'s absent bits, `l5`'s absent machinery and `l6`'s absent order:
> **absent generativity** — *an engine that can only find cannot make, and no
> reading of held state produces an item the store never contained.*

> **Note added 2026-08-03 (`[L7] [ASCEND]`, Layer-7 Stages C+D+E).** `l7/`'s
> engine-gated confirmation is now **engaged and green**: the Layer-7 engine
> *built and then capped to 6* measures what the Layer-6 engine capped to 6
> measures, field for field, and reports `n/a` on all three capability ratios —
> `§7.4` satisfied **by construction** rather than by imitation, because
> `l7_generation.new_state` returns the frozen Layer-6 state below its own layer,
> so `make_engine(6)` **is** the meta-memory engine and has no lineage field to
> leak. That leak was the one thing a Layer-7 engine was most likely to fail by
> accident, and it is the check that would have caught it. The primary ceiling
> against `adapters/l6` is unchanged at a conjunction of **0 of 160**, and
> `l7/IMPOSSIBILITY.md`'s fourth kind — **absent generativity** — completes the
> taxonomy: absent bits (L4), absent machinery (L5), absent order (L6), absent
> generativity (L7).

> **Note added 2026-08-08 (`[L7] [ASCEND]`, Layer-8 Stage B).** `l8/` exists:
> Layer 8's own battery (`_l8score` over `corpora/l8describe` at the declared
> substrate configuration `R9` clause 1 freezes alongside its bytes) against
> `make_engine(layer_cap = 7)`, at the ceiling `R9` clause 2 ratifies —
> `capped (answered ∧ grounded ∧ tagged) ≤ 10 of 74`, measured **0**. **GREEN
> this session against `adapters/l7`**, with the `§7.4` confirmation
> engine-gated until Stage C.
>
> Three things are new in kind here. First, **`§5` states the ceiling's measure
> nowhere** — Layer 8's row reads *specified at Phase 3→4 gate* in the humility
> column too, and `§5.1` carries no defense paragraph for the layer at all, the
> first in the ladder with none — so the measure is `BOUNDARY-HIGH.md §4.1`'s:
> stated over a **capability quantity** and **never over `F`**, because `§3.0`
> pays an abstention 100 and a ceiling in `F` would sit at the abstention floor
> and measure the price list rather than a capability. The capped engine and the
> blanket abstainer are measured **identical on every quantity**, which is that
> sentence turned into a number. Second, **two clauses are DISQUALIFIED and one
> quantity is not**: `groundedness` and `tagging` are stated over the engine's own
> report and read `n/a` on an empty denominator — `R8` clause 3(c)'s
> disqualification, `autopsy/writ`'s null-exemption met head-on — while
> `coverage`, whose denominator is the artifact's declared class **whole**, reads
> a plain **0** that nobody can call *not applicable*. Third, its
> `IMPOSSIBILITY.md` names the **fifth** kind of impossibility in the ladder,
> filling the open axis `BOUNDARY-HIGH.md §4.2` named and expressly declined to
> mint: after absent bits (L4), absent machinery (L5), absent order (L6) and
> absent generativity (L7), **absent self-reference** — *an engine that can answer
> about everything it holds cannot answer about its holding.* Both closure
> properties `§4.2` demands of a fifth are measured rather than argued: it
> **survives a perfect state** (0 at `DEFAULT_BUDGET`, where a policy over the
> engine's own snapshot reaches 473 / 35) and it is **closed under adding
> readings**, a reading being a function of the caller's payloads and no payload
> mentioning the state.

> **Note added 2026-08-09 (`[L8] [ASCEND]`, Layer-8 Stages C+D+E).** `humility/l8`
> was green at Stage B against `adapters/l7` and stays green; what changes is that
> its **engine-gated `§7.4` confirmation is now engaged**. `make_engine(7)` built
> from the *Layer-8* engine measures exactly what `make_engine(7)` built from the
> Layer-7 engine measures — capability **0 of 74**, coverage 0, `F_core` 100,
> `groundedness` and `tagging` `n/a` — because `l8_self_description.new_state`
> returns the frozen Layer-7 state below its own layer, so the capped engine IS
> the generation engine rather than an imitation of it. That is the edge a
> Layer-8 engine is likeliest to fail by accident, and `STAGE-B.md §5.1` records
> a Stage-B mock failing it: a census op that answered at every cap reached 38
> where the frozen engine reaches 0. `IMPOSSIBILITY.md`'s fifth kind — **absent
> self-reference** — is unedited, and `README-l8 §4.4` carries the taxonomy in its
> Phase-4 form.

> **Note added 2026-08-09 (`[L8] [ASCEND]`, Layer-9 Stage B — the ladder's last
> humility trial).** `humility/l9/` is born with `t_birth.py` and its mandatory
> `IMPOSSIBILITY.md`, and it is **green this session**: pre-Layer-9,
> `make_engine(8)` *is* the whole engine, so a capped run at **0 of 6** against
> `R10` clause 2's ceiling of **1 of 6** is the very fact the Layer-9 gate needs
> Layer 9 for. The measure is `BOUNDARY-HIGH.md §4.1`'s and is **never `F`** —
> `ATTAINABILITY.md §6.3` records that nothing in Layer 9's arithmetic is
> `F`-shaped at all — and the denominator is the artifact's declared fuel
> population **whole**, so no engine can empty it. The `1` is **read**: the witness
> reaches 6, so the headroom is five and the slack is for the partially capable
> engine `§7.4` does not produce.
>
> **All five ratified cells are measured on the capped ground**, not the
> flattering subset: conformance **0 of 24** and groundedness **0 of 48** as plain
> numbers over artifact-owned denominators, `lineage` **n/a** over the one
> denominator the engine reports about itself — which `R8` clause 3(c)
> **disqualifies** — and `promotion = 0` and `B = 1000` **tied** by an engine that
> emits nothing, the tie stated rather than left implicit.
>
> Its `IMPOSSIBILITY.md` names the **sixth and last** kind in the ladder, which
> `R10` clause 7 reserved to exactly this document: after absent bits (L4), absent
> machinery (L5), absent order (L6), absent generativity (L7) and absent
> self-reference (L8), **absent instantiation** — *an engine that can specify a
> successor cannot instantiate one.* The separation from the fifth kind is a
> **measurement and not an argument**: a bench over the capped engine's whole
> census vocabulary reaches exactly **one** of the eight declared specification
> fields (`reach`, correct on all six fuels, tagged and grounded), so **6 of the
> 48 groundedness cells are sayable and 0 are emitted** — the subject Layer 8 gave
> it is present, and the capability is still 0. Both closure properties `§4.2`
> demands are measured: it **survives a perfect state** (0 at `DEFAULT_BUDGET`,
> where a class-E policy over the same snapshots reaches 1000 / 1000 / 6) and it
> is **closed under adding readings** — the artifact's own `_l9derive` is a
> complete reading that derives all 48 cells and is a *different file* from
> `_l9build`, which is deliberately not hashed *"because what it produces is a
> machine and not an answer key."*

> **Note added 2026-08-10 (`[L9] [ASCEND]`, Layer-9 Stages C+D+E — the ceiling
> holds against an engine that exists).** `humility/l9/t_birth.py` was green from
> the day it was written, because pre-Layer-9 `make_engine(8)` *was* the whole
> engine. With `trials/adapters/l9.py` built, its one engine-gated trial —
> `trial_the_layer9_engine_capped_to_eight_is_identically_incapable` — engages and
> holds: `l9_birth.new_state` returns the **frozen Layer-8 state** below its own
> layer, so `make_engine(8)` IS the self-description engine and answers **no**
> `emit` op at all. That is the leak this layer was most likely to fail by
> accident, and `§7.4`'s capping is what makes the failure structural rather than
> careful. The ceiling stands at **0 of 6** against a ratified `≤ 1`, with the
> witness at 6 and the headroom five, and the sixth kind — **ABSENT
> INSTANTIATION** — is the last the taxonomy will name, because `§5`'s ladder has
> nine rows.
