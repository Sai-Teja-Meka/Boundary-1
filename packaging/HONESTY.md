# HONESTY.md — the claims discipline

`[L4] [PACKAGE]`, 2026-07-26. Read this before citing anything in
[`README-public.md`](README-public.md).

Every autopsy in this repository convicted a system of the same thing: writing
down the metadata that would have made it correct, and then never reading it
where it counted (`autopsy/GAPMAP.md §2`). A benchmark's version of that sin is a
claim nothing checks. This file is the claim ledger, and the rule it runs on is
simple: **anything stated here that could be a trial, is one.**

---

## 1. What this is

**An executable correctness specification for memory.** Nine capability layers in
a fixed order, each with a ratified threshold, each with a structural argument
that the layer below it cannot pass — and all of it as running code, not prose.
The specification is the trial suite. If the spec and a document disagree, the
suite is right.

**A deterministic reference floor.** Every measurement is exact-integer or exact
rational arithmetic, byte-identical on every platform and every run, with no
model anywhere in the loop and no third-party dependency at all. Where the
literature grades by token overlap or by an uncached call to a hosted model, this
grades by code you can read, on corpora that regenerate byte-for-byte from a
seed. That is a *floor*, deliberately: it says what any system must at least be
able to do, exactly, before fuzzier grading is worth arguing about.

**A teaching artifact.** The layer READMEs state what each layer *cannot* express
as carefully as what it can, every gate carries its arithmetic before it carries
an engine, and two failed ascensions are in the log with their numbers. The
mistakes are the pedagogy; they are not cleaned up.

## 2. What this is not

**Not a production memory library.** There is no server, no persistence layer
beyond one JSON snapshot, no concurrency, no eviction tuned for a workload, no
API stability promise. The engine holds a few thousand events under a hard cell
budget and is measured on corpora of tens of thousands. Do not put it behind a
product.

**Not a neural-retrieval competitor.** There are no embeddings, no learned
ranking, no semantic similarity, and there will not be: the import whitelist is
frozen at nine standard-library modules and floats are prohibited in the core.
Layer 2 is deliberately the *surface* half of activation — cue-dependent
retrieval over a deterministic index — and never semantic spread. A system with
embeddings will beat it on any task where paraphrase matters. That is not the
claim.

**Not a ranking of other people's systems.** Seven systems were read from source
and their designs are documented in `autopsy/`, pinned to commits. **None of them
has been run or scored here.** The adapter stubs for Mem0 and Letta stop short of
the call on purpose. Any table putting a number beside another project's name
would be a number this repository did not measure.

**Not a general-purpose corpus.** `corpora/real-sessions/v1` is 25 events written
by one project about itself. It is evidence about *transfer*; it is far too small
and far too partial to gate anything, and no ratified threshold binds on it.

> **Note added 2026-08-11 (`[L9] [PACKAGE]`).** There are now **two**:
> `corpora/real-sessions/v2` is 66 events, frozen under `R11` clause 6 after the
> freeze had been blocked since 2026-08-07. The paragraph above stands as written
> and every word of its *judgement* survives the change — 66 events written by
> one project about itself is still far too small and far too partial to gate
> anything, and no ratified threshold binds on it either. What moved is a count.
> What did **not** move is the reason the count matters: see §4's *"the corpora
> are ours"*, which is where this document says how little the increase bought.

**Not published.** Repository visibility, write-ups and the grading of external
systems are human decisions, taken one deliberate step at a time. This session
prepared the artifact; it did not ship it.

## 3. The strain-2 story, told straight

The `[L4] [STRAIN]` session pointed the engines' own thesis at our engine, and it
held.

A field note from routine dogfooding found a seam: an attribute key that reads as
an assertion but does **not** invert — a payload the schema cannot rebuild —
leaves the atlas marked `None`. When the budget then released that episode, the
engine booked it as a **demotion**, the lossless kind, and `read(t)` abstained on
it forever afterwards. Eight such writes at a 40-cell cap produced *demotions 7,
forgetting-record count 0, `read(0)` → nothing*. The one structure whose entire
job is to say what is gone said nothing was.

That is **exactly** the sin four autopsies convicted four systems of —
*recorded but never binding*, the thesis of `autopsy/GAPMAP.md §2` — and the one
structure whose entire job is to say what is gone is where it landed. Ours was
not a special case. It was an instance.

It was fixed **red first**. The strain trial was written before the fix and its
recorded failure message is the engine's own accusation — *"the engine books 7
demotions but regenerates 0 events."* The trial demands truthful **accounting**,
not a particular policy: a non-invertible fold is either forgotten (the record
gains its count and its mass, `read(t)` abstains consistently), or refused
demotion and held as an episode, or refused outright with `t` unspent — and it is
**never** booked as demoted while unregenerable. Every identity is asserted
against the partition read off the ordinary query interface, never against the
counters' own arithmetic, which is the difference between a ledger that closes
and a ledger that is true.

The fix made invertibility the demotion invariant, and corrected bookings made
before a key's inversion died, atomically, on the write that kills it. Measured
after: 0 false demotions, 6 recorded losses with their mass, 1 held episode, one
deterministic refusal, `read(t)` abstaining on exactly the 6.

Three things about that episode are the reason it is in this file rather than
only in the log:

* **No frozen corpus reaches the path.** `murk` has 18 atlas keys, `chronicle`
  17, `l4stream` 16, all `None`-free. The whole pre-existing suite ran
  outcome-identical before and after the fix and every anchor came through
  byte-identical. **A bug invisible to every gate we had is exactly the kind a
  benchmark is most likely to ship.** It was found by using the thing, not by
  measuring it.
* **The trial that catches it is now permanent**, on fixtures written for it.
* **The engine's own scores did not move**, which means nothing here was fixed
  *because* it improved a number.

Two other engine-breaking findings from the same layer are in the log with the
same treatment: a shedding loop that broke on its first coarsening step and on
`chronicle` turned 15 137 writes into refusals and **4 924 wrong current-value
answers** — the one way this design can be made to lie — and a 124-cell
under-report of the footprint under pricing rule P. Both were fixed rather than
relaxed. Three of that session's own trials went red against its first draft.

## 4. The methodology note — the evidence both ways

**Determinism is real, and it is the strongest thing here.** Identical inputs
give byte-identical states and answers, enforced by a laws trial class, on every
platform. Every corpus regenerates byte-for-byte from its seed. There is no
model, no clock, no float, no entropy. Nothing in the published numbers depends
on a service being up or a temperature being 0.

**The gates are load-bearing, and that is measured rather than argued.** For each
claimed layer, the engine capped one layer below is run through the identical
interface on the new layer's own tasks and must score at or below a declared
ceiling: measured **cue-C 0** against 100 at Layer 2, **weighted-C 92** against
300 at Layer 3 (34 for the frozen Layer-2 engine capped the same way), and
**reconstruction F 300–302** against 400 at Layer 4. Each ships an
`IMPOSSIBILITY.md` giving a *structural* reason, not an empirical one; the
Layer-4 argument reaches a pigeonhole — thousands of distinct evicted payloads
into at most 35 integer cells admits no injective map.

**Attainability precedes authority.** Since Layer 3, no gate may bind until the
arithmetic showing it lies strictly below the oracle ceiling and strictly above
every named capability-free baseline has been computed and recorded. That rule
exists because a gate was found unsatisfiable *after* it was ratified, and it has
since stopped a second one: the Layer-4 attainability session computed that the
`chronicle` family could not admit the ratified footprint under any policy,
**withheld the engine, and stopped**. A human ruling moved the binding corpus;
no threshold was touched, and both failures are in the log with their numbers.

Now the other side of the ledger.

**The corpora are ours.** All seven synthetic corpora were written by the
same project that wrote the engine, and two of them (`l3streamb`, `l4stream`)
were frozen *specifically* because an earlier corpus could not discriminate. That
is defensible — a corpus that cannot tell a capability from its absence is
useless for gating, and the reasoning is recorded in a frozen ruling rather than
in a commit message — but it is exactly the shape of a benchmark tuned to its
engine, and a reader is entitled to weigh it as such. The single mitigation is
the transfer tier, and the transfer tier is 25 events.

> **Note added 2026-08-11 (`[L9] [PACKAGE]`) — the transfer tier is 66 events,
> and that is a smaller improvement than it sounds.** The paragraph above stands
> as written; the last clause is the only one that moves, and it moves from 25 to
> 66. `corpora/real-sessions/v2` is frozen and checksum-bound, cut after all nine
> layers were claimed, and the transfer table in `README-public.md` now measures
> both versions side by side.
>
> **What it bought, stated against what a reader would hope it bought.** It
> retires *"the mitigation is five claimed layers stale"*, which was true for four
> moves and was the sharper half of the complaint. It does **not** retire the
> complaint. Layers 5, 6 and 7 are still `n/a` on this corpus, for the same three
> different reasons; Layers 8 and 9 are not measured on it at all; and the corpus
> is still written by the project that wrote the engine, about that project. Two
> and a half times as many events did not move a single tier from `n/a` to a
> score, and `packaging/CATALOG.md §2.4` is the entry that explains why — a
> declared reading that narrows removes a layer's discriminating case, and this
> project's own reading narrows at three consecutive layers.
>
> **And the count of synthetic corpora above is stale in the other direction.**
> There are now **twelve** generated corpora, not seven, and the post-§8.6 stock
> frozen **by ruling** — `l3streamb` (`R1`), `l4stream` (`R4`), `l5stream` (`R6`),
> `l6battery`/`l6batteryb` (`R7`), `l7compose` (`R8`), `l8describe` (`R9`),
> `l9birth` (`R10`) — is now the clear majority of them. That cuts *against* this
> project on exactly the axis the paragraph names, which is why it is recorded
> here rather than in the paragraph that would have made it look smaller.

**Layer 4 does not transfer to our own real data.** On
`corpora/real-sessions/v1` the facet map reads 0 assertions and every payload is
un-rowable, so consolidation builds nothing and degenerates exactly to Layer-3
forgetting. Worse for us: the reference *external* engine, which cannot forget at
all, reconstructs **11 of 25** real events against our **2**. That is not a bug —
fidelity counts events, fill-then-refuse maximizes count, our importance law
spends the budget on the two most recent — but it is a real result and it is in
the public scorecard, not in a footnote.

> **Note added 2026-08-11 (`[L9] [PACKAGE]`) — measured a third time, and it held
> both ways.** On the frozen 66-event `corpora/real-sessions/v2` the facet map
> still reads **0** assertions, every payload is still un-rowable, consolidation
> still degenerates **exactly** to Layer-3 forgetting — 12 answered against 12
> retained at the same cap — and the reference engine that cannot forget still
> reconstructs more: **27 of 66 against our 12**. The inversion has now been
> measured at three scales, **11 vs 2, 22 vs 7, 27 vs 12**, and it has never once
> gone our way. The paragraph above stands; what this note adds is that it is not
> an artefact of 25 events.

**We published a prediction about our own instrument and it was wrong.** This
section is where a project says what its own instruments cannot grade; this is
the one entry that also says what it **predicted, tested and got wrong**, which
is a different and less comfortable thing.

The prediction: this project's own declared dogfood reading had removed the
discriminating case of three consecutive layers — no key of it is set-once (L6),
its vocabulary and the composition rule's are disjoint (L7), it emits no weight
field so the forcing region is unreachable (L8) — and the session that noticed
the pattern **staked it in advance on a named future layer**, writing that *"at
Layer 9 the same shape reads `the reading cannot emit`."* Layer 9 was then built,
and the store was asked in that layer's own terms.

**It emitted.** On six cumulative prefixes every fuel emits, the six derived
specifications are pairwise distinct, and a fuel-independent emitter is bounded
at 583‰ against a gate of 1000. The prediction is **REFUTED**, by a trial written
so that it could have gone the other way, on the same store. Half of it survives
and is priced rather than conceded — two of eight declared fields are degenerate
on this store, worth 12 of 48 cells to a constant emitter for free — so the
pattern is *present in the arithmetic and absent from the verdict*.

`packaging/CATALOG.md §2.4` carries it as a catalog entry with the measured
boundary condition that separates the three hits from the miss. It is here as
well, and here it is the shorter point: **a pattern this project proposed about
itself was killed by this project's own measurement, and the miss is published
with the same emphasis the three confirmations got.**

**The facet map is a declared reading, not a learner.** Layer 4 derives from a
frozen table of five grammar kinds. An event outside it is irreducible however
regular it looks. What is claimed is derivation from a *declared* schema; schema
discovery is not claimed, and the real-sessions result is what that limit looks
like from outside.

**One measured number is not measured in the suite.** The Layer-4 humility
whole-stream run costs ~663 seconds — fifteen times the entire suite — so it was
measured **once, out of suite**, at reconstruction F = 302, with its reproduction
command recorded. What runs every time is a declared prefix ladder converging on
it from below (292 → 297 → 300) plus a scale-invariance assertion. The distinction
is stated wherever the number appears.

**The 26‰ cue-reach is a real cost, not a footnote.** Layer 4 buys its
compression by closing the associative channel on demoted content. We chose to
measure and publish that rather than describe it, but it is a capability the
engine had at Layer 3 and does not have at Layer 4 for anything it demoted.

> **Note added 2026-08-01 (`[L5] [ASCEND]`).** **Prospection is now built and
> claimed**, so the count below is superseded — four layers are unbuilt, not
> five, and a claim about what this benchmark proves is a claim about five
> layers. The paragraph stands as written rather than being edited, in the form
> `R6` clause 3 established. Nothing else in this document changes: no published
> number moved, and the two limitations either side of this note (the 26‰
> cue-reach, and ordering as a design commitment rather than a finding) are
> untouched and still hold — Layer 5 is asserted to presuppose Layer 4 by this
> constitution, not shown to by anything here.

> **Note added 2026-08-02 (`[L6] [ASCEND]`, Layer 6 claimed).** **Meta-memory is
> now built and claimed**, so the count is superseded again — **three** layers
> are unbuilt (generation, self-description, birth), and two of those still have
> no thresholds. Both notes stand as written rather than being edited, in the
> form `R6` clause 3 established, and the paragraph they qualify stands too.
>
> One limitation this document carries **is** changed by Layer 6 and the change
> is in the uncomfortable direction, so it is recorded here rather than left for
> the rewrite: this repository now ships an engine that is **wrong on purpose**.
> On `corpora/l6batteryb` it answers 100 queries incorrectly, by construction and
> not by defect — a theorem in that artifact makes every reader wrong on exactly
> one member of each of its 100 mirror pairs, and the whole point of the layer is
> that the engine says `500` before it does so. Any published fidelity number for
> Layer 6 is therefore `F 955`, **not** the `F 1000` the layers below reach, and
> quoting it beside them without the theorem is the citation error this document
> exists to forbid. A later `PACKAGE` move owns the scorecard row; what is owed
> now is the caveat, not the table.

> **Note added 2026-08-11 (`[L9] [PACKAGE]`, the final PACKAGE) — the count below
> reaches ZERO, and this chain of notes ends.** The paragraph below and the four
> notes around it stand exactly as written (`R6` clause 3). **All nine layers are
> claimed**, all eleven of the upper threshold cells are ratified — `R9`'s six of
> seven with the calibration cell **refused**, `R10`'s five with **none** refused
> — and `BOUNDARY-HIGH.md` still declares no number of its own. So *"any claim
> about what this benchmark proves is a claim about four layers"* becomes a claim
> about nine.
>
> **What that does not license.** Nine claimed layers is nine gates cleared on
> corpora this project wrote, which is the same limitation the section above
> states and does not weaken by being multiplied. Two of the nine now ship
> engines this document has had to warn about — one **wrong on purpose** at Layer
> 6, one that **returns items no event ever carried** at Layer 7 — and the two
> newest add a third and a fourth thing to disclose rather than to boast about:
> Layer 8's calibration cell was **refused outright** rather than cleared, and
> Layer 9's *"from the self-model alone"* is a source restriction that is
> **checkable and not falsifiable by replay** (`R10` clause 6(b)). Both are in
> the public scorecard's own tier text, and a reader quoting "nine of nine"
> without them is quoting a count and not a result.

**Five layers are unbuilt.** Prospection, meta-memory, generation,
self-description and birth are specified and unclaimed, and two of them have no
thresholds yet. Any claim about what this benchmark proves is a claim about four
layers.

**Ordering is a design commitment, not a finding.** That memory capability is
ladder-shaped — that consolidation presupposes forgetting, which presupposes
recall — is asserted by this constitution and is not established by anything here.
An architecture that reached Layer 5 without Layer 3 would not be caught by this
benchmark; it would simply score 0 on Layer 3 and be right to.

## 5. What grading an external system would require

Every adapter stub in `trials/adapters/external/` stops short of the call, and
the reason is not squeamishness:

* **A key and a socket produce an unreproducible number.** No session in this
  project fetches credentials or opens a network connection. A score obtained
  that way could not be reproduced by a reader, which is the criticism this
  project levelled at an uncached, single-call `gpt-4o` judge in someone else's
  harness.
* **The result would not be deterministic.** An LLM-extraction pipeline returns
  different memories on different runs. The harness compares exactly. The honest
  way to grade such a system is to say plainly that the number is a *sample*, and
  that is a call for a human to make.
* **The adapter must invent things, and every invention must be declared.** None
  of the systems read assigns an engine-owned logical `t`; none exposes
  capability capping, so a humility run is not expressible against them at all;
  a ranked search result must be turned into one answer or an abstention by a
  rule the adapter chooses. Each of those is the adapter's editorial decision and
  belongs in the report beside the score, not behind it.

The mappings are written down now precisely so they can be argued with before any
number exists.

## 6. How to cite the numbers here

* Give the **commit**. Every measurement in `README-public.md` is reproducible
  from a checkout with `python3 -m trials --engine ours` and `python3
  trials/run.py`, and both are cheap. A number without a commit is not a claim
  about this repository.
* Say **which corpus**. `weighted-C 917` is Layer 3 on `l3streamb`. The same
  engine scores 174 on `l3stream`, and both numbers are true.
* Do not quote a **capped** score as an engine's score. Capped runs are the
  humility measurement; a capped engine is deliberately handicapped.
* Do not turn a **transfer** number into a general one, in either direction. 25
  events is 25 events.
* Do not attribute the lenient LLM judge to **LoCoMo**. The in-repo judge is
  token-F1; the model judge is a downstream addition.
* Do not quote **`novelty 1000`** without naming the **store** it was measured
  against. It is a canonical-byte comparison, and `strain/l7` measures the
  byte-novel share of the engine's own generations falling `60 → 30 → 0` as the
  caller writes them back. It is the one measure here whose *referent moves*, and
  `packaging/CATALOG.md §2.2` is the note.
* Do not quote **`F 955`** at Layer 6 beside the `F 1000` of the layers below
  without the theorem. That engine is wrong 100 times **by construction**, and
  saying so first is the entire capability.
* Nothing here has been **peer-reviewed, replicated externally, or run against
  another live system**. Seven layers of a nine-layer specification are built and
  certified against corpora this project wrote; the last two have **no thresholds
  at all**. That is the whole of it.

> **Note added 2026-08-11 (`[L9] [PACKAGE]`) — the last bullet's two counts move
> and its first sentence does not.** *"Seven layers of a nine-layer
> specification"* is now **nine of nine**, and *"the last two have no thresholds
> at all"* is now eleven ratified cells in `R9` and `R10`. **Nothing here has
> still been peer-reviewed, replicated externally, or run against another live
> system**, and that sentence is the load-bearing one: it was true at four
> claimed layers and it is true at nine. Completing a ladder is not external
> validation of it, and the two facts have to be quoted together or not at all.
>
> **Two citation rules are added by the last two layers**, in the shape the
> Layer-6 and Layer-7 ones took:
>
> * Do not quote Layer 8 as *calibrated*. `R9` clause 3 **REFUSED** the
>   calibration cell of that gate outright, on a subject-matter ground: at Layer 8
>   a non-empty negative class is a property of a bad engine and never of the
>   artifact. `ECE 0` and `AUROC n/a` are computed and published **ungated**
>   beside the row, and a reader who reads them as a cleared cell is reading a
>   refusal as a pass.
> * Do not quote Layer 9's *"from the self-model alone"* as a measured property.
>   `R10` clause 6(b) rules it a property of the emitter's **committed source**,
>   and rules in the same sentence that a source restriction is **checkable and
>   NOT falsifiable by replay**. Every other clause in this ladder can be broken
>   by a run; that one cannot. What a run *can* break is the *exhibited* half of
>   emission groundedness, and the disloyal successor at 625 is that run.
>
> And one that is retired rather than added: `corpora/real-sessions` is two
> versions now, so *"say which corpus"* has become *"say which corpus and which
> version"*. `v1`'s 25 events and `v2`'s 66 are both published, both frozen, both
> re-measured every run, and they disagree about nothing except size.

> **Note added 2026-08-07 (`[L7] [PACKAGE]`).** The three notes below and the
> paragraph they qualify stand as written (`R6` clause 3); what changes here is
> that the **counts they correct are now correct in the document itself** —
> `README-public.md` states seven of nine and publishes the `L5`, `L6` and `L7`
> rows, and this move owned that rewrite. Two limitations are **added** rather
> than corrected, and both are uncomfortable in the direction that matters.
>
> **(1) The transfer corpus could not be re-frozen, and the blocker is our own
> memory.** `corpora/real-sessions` is still `v1` at 25 events, three claimed
> layers stale, because this move repeated the freeze procedure at 50 events and
> **the scrub stopped it**: the store carries `v1`'s own corpus checksum in full,
> quoted inside the `[L4] [PACKAGE]` summary that recorded the freeze. It is a
> true positive of the pattern and a false positive of its purpose, and no
> session may resolve it — freezing over a live finding is irreversible (§9.2),
> editing the corpus contradicts *"the scrub reports; it never edits"*, and
> narrowing the pattern is relaxing an instrument to admit a finding.
> `corpora/real-sessions/V2-FREEZE-STOPPED.md` is the record. So **the single
> mitigation for "the corpora are ours" is still 25 events**, and the 50-event
> re-run published beside it is explicitly **out of suite** and unfrozen.
>
> **(2) The one place the store grew, it grew worse.** On the 50-event store four
> events are **not uniquely cueable at all**, where at 25 every one was. Three
> are the intentions, which carry no cue surface by construction. The fourth is a
> session summary — store `t = 12`, the `[L2] [ASCEND] recall` line — whose every
> token is now carried in full by some other event. **The session that built
> recall is the one the store can no longer find by cue.** Nothing broke; the
> corpus grew. It is blocking (`CATALOG.md §1`) arriving on real fuel by growth
> alone, and it is the clearest evidence in this repository that a memory's cue
> surface saturates.
>
> One thing this move did **not** do, recorded because it would have been easy:
> `laws/t_rulings.py::REFUSED_STOCK` was left untouched. The live store measures
> `absent = 0` through `R8` clause 1's own instrument and would join the refused
> class — but extending a ruling's holding to an artifact a human never ruled on
> is a ruling's business, so what this session produced is the measurement such a
> ruling would be taken on, and not the ruling.

> **Note added 2026-08-03 (`[L7] [ASCEND]`, Layer 7 claimed).** The count above
> is superseded again: **two** layers are unbuilt, not three — self-description
> and birth — and both still have *no thresholds at all* until `BOUNDARY-HIGH.md`
> is written at the Phase 3→4 gate, which is unchanged and is the more important
> half of the sentence. The scorecard tiers this document points at are still
> deliberately deferred to a later `PACKAGE` move.
>
> **And the limitation this layer adds, stated in the shape the Layer-6 one
> was.** Layer 6 made this repository ship an engine that is **wrong on purpose**;
> Layer 7 makes it ship one that **returns items no event ever carried**, and two
> citation rules follow. (1) `novelty = 1000` is a canonical-byte comparison
> against the store **at the moment of the run**, and `strain/l7` measures the
> byte-novel share of the engine's own generations falling `60 → 30 → 0` as the
> caller writes them back — so quoting `novelty 1000` without saying which store
> it was measured against is the citation error this document exists to forbid.
> (2) The lineage ledger is an **upper bound** and not a census: a structural
> coincidence would mark an observation as generated, which can only make the
> engine refuse to promote, and the measurement that the bound is *tight* is a
> property of `corpora/l7compose` that `ops/l7` checks and that no other artifact
> inherits. Both are in `core/layers/README-l7.md §1.4` and `§2.2`.
