# memtrials

**An executable correctness specification for memory systems.** Nine ordered
capability layers, each with a ratified threshold, each with a proof that the
layer below it cannot pass, all graded by deterministic code with no model in
the loop. **All nine are built and certified.** The ladder is complete: there is
no unclaimed row and no deferred threshold cell anywhere in it.

Retention, recall, forgetting, consolidation, prospection, meta-memory,
generation, self-description, birth. Each gate binds on a corpus a human bound
**by ruling** — `R1` through `R10`, in a frozen append-only supplement of eleven
entries — after the arithmetic showing it is attainable was computed and
machine-checked with **no engine in existence**. Five candidate substrates were
killed by that arithmetic along the way, one of them an artifact this project had
frozen a single session earlier.

The last two layers' thresholds did not exist when this document was first
written, and the sentence that said so is three paragraphs of dated notes below —
kept rather than edited, because a reading that supersedes another should have to
show the one it replaced. What settled them: `BOUNDARY-HIGH.md` was written at
the Phase 3→4 gate and **declares no number**, deferring every Layer-8 and
Layer-9 cell by name to that layer's own attainability arithmetic plus a ruling.
`R9` then ratified **six of Layer 8's seven cells and REFUSED the seventh**;
`R10` ratified **all five of Layer 9's, with none refused**. Eleven live gate
cells, none of them in `BOUNDARY.md §5`, which states no threshold for either
layer — so **no Layer-8 or Layer-9 row cites `§5` at all**.

---

## The problem

Memory systems race to **recall** and never prove they can do anything else.
There is no accepted way to show that a system forgets under a hard budget, that
it consolidates without lying about what it consolidated, that its confidence
tracks its accuracy, or that it can tell a thing it remembered from a thing it
made up. And the ground truth the field measures recall against is not reliable
enough to settle even the question it does ask.

That last sentence is not rhetoric. We audited it.

### The ground-truth audit, and what may be repeated from it

`autopsy/locomo/ANATOMY.md` (LoCoMo, commit `3eb6f2c`) sampled 60 of the 1 986
QA items with their resolved evidence and found mis-keyed answers
(`conv9:qa70`, `conv9:qa42`, `conv2:qa41`), gold drawn from outside the
conversation (`conv4:qa66`), malformed gold (`conv3:qa39`, `conv3:qa66`,
`conv8:qa19`), category mislabels (`conv0:qa3`, `conv7:qa79`, `conv4:qa46`), and
temporal keys stated as relative phrases. A published audit's 6.4% figure is
agreed as a **floor**; the sample suggests two to three times that in the
temporal and open-domain categories, with single-hop clean.

**Only numbers and techniques travel from that audit.** The LoCoMo corpus is
**CC BY-NC 4.0**, so no text of it is reproduced here, and no corpus in this
repository is derived from it. What we took is method: adversarial construction
(mis-attribution, false presupposition) rebuilt from *our own* grammars as an
abstention family (`autopsy/GAPMAP.md` **S6**), and three corpus rules —
grounding, canonical keys, closed-world honest labelling.

**The judge attribution is kept exact, because it is routinely blurred.** The
in-repo, official LoCoMo judge is **token-F1 overlap** (`evaluation.py:209–214`),
with open-domain scored on only the first `;`-clause and adversarial scored by
substring containment. The lenient `gpt-4o-mini` judge — the one measured to
accept 62.81% of wrong-but-adjacent answers — is a **downstream, third-party
addition**, not part of the LoCoMo repository. Criticising the second is not
criticising the first.

---

## Positioning

Seven systems were read from source before a line of this engine was written —
four memory engines, two evaluators, one further evaluator read later — and the
positioning below is what survived that reading. Every claim is pinned to the
commit it was traced at, exactly as the autopsies are. The full argument is
`autopsy/GAPMAP.md §4`; this is its summary.

**Against MemoryAgentBench** (commit `455306d`, MIT code; dataset licensed
separately). It is a flat, parallel-track leaderboard: four independent dataset
configs scored as `accuracy(method, task)`, dispatched per-baseline
(`agent.py:64+`), with no capability cap on the system under test and no
upper-bound assertion anywhere. It therefore **cannot express an impossibility
gate** — "a system frozen at capability N−1 must score at or below a ceiling on
task N" has no analogue in its architecture. It also has no abstention category:
a system that knows it does not know earns nothing for saying so.

**Against WRIT** (commit `3c0900a`, v0.2.0; MIT declared in `package.json:23`,
no `LICENSE` file; the independent project of Mark Hendrickson, posted as a
complementary benchmark in the comments of Penfield Labs' proposal — the two are
separate work). WRIT is the second independent evaluator to lack
impossibility-gating (flat 16-way union, `types.ts:16–32`; grouping never
ordering, `runner.ts:77–112`), and the first found to contain a mechanism
pointing the *other* way: `AdapterCapabilities` lets a system declare a
capability `false`, which sets that score `null`, and `null` is filtered out of
**both** numerator and denominator (`evaluator.ts:545–548`, stated outright at
`docs/metrics.md:204`). A system exempts itself by declaring itself incapable.
Here the capped engine is run through the identical interface on the new layer's
own tasks, must abstain rather than raise, and has its abstentions **scored**
against a declared ceiling. Provenance in WRIT is likewise a property of the
*store*, probed out-of-band on 5 of 77 scenarios and opt-out-able, while the
answer's own `cited_sources` is read by **zero** lines of scoring; from Layer 7
here an untagged answer scores 0 however correct.

**The fourth axis, and the one nobody occupies.** What the field calls
"selective forgetting" is **supersession reasoning** — answer with the newest
value (`templates.py:80`). Generative Agents writes an `expiration` field and
never reads it to evict (`associative_memory.py:79–82`, commit `fe05a71`); Mem0
gates decay to its platform and hides rather than deletes (commit `d6d89c9`);
Graphiti invalidates and never evicts (commit `3bb2d0b`); Letta demotes into an
**unbounded** cold tier (commit `b76da90`). **Removal under a hard budget is
untested by every system and every evaluator we read.** Layer 3 gates it.

One thesis ties the four engines together, and it is the reason this project
exists: **recorded but never binding.** Each writes the metadata that would make
it correct — the expiry, the source flag, the `invalid_at`, the
derived-vs-original marker — and then never reads it where it would count.

### Five substrate kills, and what they cost us

The claim a benchmark is least able to make about itself is that its corpora are
not tuned to its engine. What this one can put on the record instead is the list
of its own artifacts that were **disqualified by arithmetic**, each with its
cause recorded verbatim in a frozen ruling and each still running in the suite as
an ungated diagnostic:

| # | artifact | why it cannot carry a gate |
|---|---|---|
| 1 | `l3stream` (`R1`) | its budget-worth of heaviest items holds **190‰** of the mass, so an 850‰ gate is unreachable by *any* retain-or-drop policy, including a perfect one |
| 2–3 | `chronicle` + `murk` at Layer 4 (`R4`) | the exact history schema costs **384‰** against a 250‰ gate, short by 52 872 cells, *because identification does not compress* — **and** a current-value table with no history whatsoever reaches **95%** of the oracle, so the corpus cannot tell consolidation from a table of last-writes |
| 4 | `l6battery` (`R7`) | on `murk`, **evidence that ranks also resolves** — `§8.7` injects every defect by visible construction, so a stream-only rule recovers each family exactly. Demoted **one session after this project froze it**, by a limit that same session measured and published about itself |
| 5 | the **whole existing stock** at Layer 7 (`R8`) | across 85 954 answerable queries drawn from every frozen artifact's own battery, **not one** answer is absent from its own stream, so the generation-required class is empty everywhere and a gate citing novelty or tagging measures nothing. Recorded as a **refusal to bind** rather than a demotion — nothing was demoted, no byte moved, and the survey is a **trial**, so a corpus frozen later that *did* force a composition goes red rather than passing unnoticed |

Two of the five were found by sessions that **stopped and withheld the engine**
at the sanctioned boundary rather than shipping around the finding. All five were
resolved by a human ruling, none by a session's convenience, and no threshold in
`BOUNDARY.md §5` has ever moved.

---

## The scorecard

Nine layers claimed. Gates for Layers 1–7 are `BOUNDARY.md §5`, unchanged; the
corpus each gate binds on is settled by `BOUNDARY-RULINGS.md` R1 (Layer 3), R4
(Layer 4), R6 (Layer 5), R7 (Layer 6) and R8 (Layer 7). **Layers 8 and 9 have no
`§5` threshold to be unchanged**: their gates are `R9` and `R10` outright, bound
to `corpora/l8describe` and `corpora/l9birth` at the declared substrate
configuration `budget_cap = raw_cells // 3`. Reproduce with:

```
python3 -m trials --engine ours          # the seven-tier card, plus the transfer tier
python3 trials/run.py                    # the actual gate: the whole suite
```

**One scope note, stated rather than left to be discovered.** `python3 -m trials`
prints the tiers for Layers 1–7. Its gate table is keyed by trial *path*
(`ascension/lN/…`), and the Layer-8 and Layer-9 gate constants live in the shared
task modules `trials/_l8tasks.py` and `trials/_l9tasks.py` instead — so the card
does not print those two tiers, and extending it is a change to the card and not
to what is published. The two rows below are therefore **re-measured by the suite
itself** on every run (`trials/ops/packaging/t_scorecard.py`), against the same
`trials/laws/t_rulings.py` registry every other gate on this table is read from.
They are checked at least as hard as the seven above; they are printed in one
fewer place.

| layer | ratified gate | measured | verdict | humility ceiling | capped engine, measured |
|---|---|---|---|---|---|
| **L1** Retention | F=1000, C≥995, B=1000, snapshot byte-identical | F 1000 · C 1000 · B 1000 (chronicle 50k, sessions 5k, murk 10k) | PASS | — (floor: no lower layer to cap against) | — |
| **L2** Recall | cue-C≥900, F≥950, B=1000 | cue-C 1000 · F 1000 · B 1000 | PASS | capped cue-C ≤ 100 | **capped cue-C 0** (`make_engine(1)`) |
| **L3** Forgetting | weighted-C≥850, unweighted-C≥90, F≥950, B=1000 | weighted-C 917 · unweighted-C 91 · F 1000 · B 1000 (`l3streamb`, 10× budget) | PASS | capped weighted-C ≤ 300 | **capped weighted-C 92** (`make_engine(2)`; 34 for the frozen L2 engine capped the same way) |
| **L4** Consolidation | footprint≤250, reconstruction F≥900, C≥850, B=1000 | footprint 250 · F 968 · C 1000 · B 1000 (`l4stream`, 20k) | PASS | capped reconstruction F ≤ 400 | **capped F 300** at `l4stream[:4000]`; 302 whole-stream, measured once out of suite |
| **L5** Prospection | trigger-precision = trigger-recall = 1000, dup-fire = miss = 0, F≥980, B=1000 | precision **1000** · recall **1000** · dup-fire **0** · miss **0** · F **1000** · B 1000 (`l5stream`, 20k) | PASS | capped trigger-recall ≤ 50 | **capped trigger-recall 0** (`make_engine(4)`) |
| **L6** Meta-memory | Brier≤40, ECE≤30, AUROC≥900, F≥950, B=1000 | Brier **23** · ECE **0** · AUROC **976** · F **955** · B 1000 (`l6batteryb`, 12k) | PASS | capped AUROC ≤ 600 | **capped AUROC 500** (`make_engine(5)`) |
| **L7** Generation | validity = novelty = tagging = 1000, promotion = 0 three deep, F≥950, B=1000, ECE≤40 | validity **1000** · novelty **1000** · tagging **1000** · promotion **0/0/0** · F **1000** · B 1000 · ECE **0** (`l7compose`, 12k) | PASS | capped (novel∧valid∧tagged) ≤ 50 | **capped conjunction 0** of 160 (`make_engine(6)`) |
| **L8** Self-description | coverage≥450, F≥650, groundedness=1000, tagging=1000, B=1000 (`R9`; **no `§5` clause exists**) | coverage **514** · F_core **711** · groundedness **1000** (38/38) · tagging **1000** · B 1000 at occupancy 5 310 of 5 313 (`l8describe`) | PASS | capped capability ≤ 10 of 74 | **capped capability 0** of 74 (`make_engine(7)`), at a witness of 38 |
| **L9** Birth | conformance=1000, groundedness=1000, promotion=0 three deep, lineage=1000, B=1000 (`R10`; **no `§5` clause exists**) | conformance **1000** (24/24) · groundedness **1000** (48/48, two-sided) · promotion **0/0/0** · lineage **1000** · B 1000, refused 0, breaches 0 (`l9birth`, six fuels) | PASS | capped capability ≤ 1 of 6 | **capped capability 0** of 6 (`make_engine(8)`), at a witness of 6 |

Every gate printed by `python3 -m trials` is read out of
`trials/laws/t_rulings.py::AUTHORIZED_GATES`, the registry that binds each
threshold to a literal §5 clause or a ruling and forbids any gate constant under
`trials/` that is not in it. A number on this table that drifted from the engine
is a red trial (`trials/ops/packaging/t_scorecard.py`).

### The five upper tiers, and what a competing system would have to show

The rows above are numbers. These are the claims they are evidence for, each
stated so somebody else's system can settle it.

**L5 Prospection — a gate that is an IDENTITY, and two promises kept on the
record.** Four of the six clauses admit no margin (`precision = recall = 1000`,
`dup-fire = miss = 0`), so `R5` clause 1 rules that the upper obligation is
discharged by **exhibiting a witness that attains** it — a stronger evidentiary
burden than a strict inequality, not a weaker one. The engine's own clock is the
auditor: a firing consumes a logical `t` of its own, so 20 000 caller writes
become **20 765** logical times and `next_t − |caller stream|` is checked against
the firings the query interface reports. **Dup-fire is therefore not a number an
engine can report its way out of.**

The demonstration nobody can stage is on this repository's own history. Two
intentions were armed in the project's dogfood store and kept:
`iid 1` armed at `[L5] [DOGFOOD]` fired **eleven moves later** at `[L6] [ASCEND]`,
exactly once; `iid 2` armed at `[L6] [DOGFOOD]` fired at `[L7] [ASCEND]`. The
ledger reads **2 fired / 0 pending**. Both are visible through `§7.1` alone as a
**one-element list** — because `dup-fire = 0` is a gate clause and an intention
that fired twice has to be visible in the *query interface*, not only in an
engine's bookkeeping.

*A competing system would have to show*: a stored condition, an evaluator on the
write path, and an emission with a place in logical time — scored exactly-once
against a corpus that declares its own satisfaction points. `autopsy/GAPMAP.md`
finds prospection **absent** in all four engines read, with Letta certified
absent on the precise distinction (schedule- and turn-count-triggered
maintenance is not condition-triggered).

**L6 Meta-memory — an engine that is wrong on purpose, and says so first.**
`corpora/l6batteryb` carries 100 **mirror pairs** whose members are
observationally identical once the entity id is blanked, with a **withheld,
balanced coin** deciding which member's first assertion is true. Regenerate the
artifact with every coin bit flipped and the stream is **byte-identical** while
the answer key changes on all 200 forcing queries — so the coin is in no function
of the stream, and every reader is wrong on exactly one member of every pair. Six
readers built to break it all measure exactly 100.

So `F 955` and **not** the `F 1000` the layers below reach, by theorem and not by
defect; the engine states `500` on each of those queries before it commits, which
is `permille(1/d)` derived and not typed; and `ECE = 0` **exactly**, because bin 5
carries 200 answers at confidence one-half against an accuracy of one-half. The
model adds **no field** to the state below it.

*A competing system would have to show*: a confidence that **ranks** — `AUROC`,
not a score — on an artifact where both classes are guaranteed non-empty.
Calibration is **absent** in all four engines and both evaluators read; a
retrieval score is not a calibrated confidence.

**L7 Generation — self-tagged recall-versus-generation, with the denominator on
the artifact.** `corpora/l7compose`'s 100 mirror pairs are **twins**: they compose
to the same item but for its `entity` field, so **the value is never the signal**,
and a balanced coin decides which member's item the stream carries. Any policy
whose lineage decision is a function of the query alone mislabels exactly one
member of every pair. This engine returns the **same value** for both members and
a **different lineage** on all 100 — so nothing in the question and nothing in the
answer could have carried the decision, and `tagging = 1000` is a capability
rather than a lookup.

Both provenance crimes are committed on purpose and both are caught by the
arithmetic. `always-observed` composes all 160 generation-class answers
**correctly**, at `F 1000` with `wrong 0`, and dies at `tagging 0/160` — a policy
right about every value it returns still ends the ascension, which is the
identity clauses doing work `§3.0`'s averaging cannot. `always-generated` clears
**six of seven** and dies at `novelty 615`, because the 100 items it tags on the
observed half of every pair **are stored**. The instrument is therefore a
**confusion matrix over two declared classes** and never a single rate.

And the ladder: `§6` names the Layer-7 self-pollution strain in the
constitution's own frozen text, so the caller re-ingests the engine's own output
three generations deep and `promotion` is scored **at every rung** — `0 / 0 / 0`,
against a ledger-blind fixture that promotes **100, then 130, then all 160** and
three deep calls every one of its own dreams a fact.

*A competing system would have to show*: that it distinguishes the two channels
at all, with both classes non-empty, with the distinction **not free** (a class
readable off the query measures a lookup), read through the ordinary query
interface, and with the **artifact** supplying the denominator — self-tagging is
not self-grading. Against `autopsy/writ` at `3c0900a` the contrast is sharper
than positioning claimed: there the answer's own `cited_sources` is read by
**zero** lines of scoring, and `checkHallucination` scores a tagged generation as
a **defect**.

**L8 Self-description — the first gate in the ladder whose whole authority is a
ruling, and the one whose calibration cell was REFUSED.** `§5` states no Layer-8
threshold, so a registry row citing a `§5` clause would be citing a clause that
does not exist; `R9` clause 2 ratified six cells and clause 3 **refused the
seventh outright**. The refusal is the interesting part and it is a
*subject-matter* refusal, not a deferral: at Layer 8 a non-empty negative class
is a property of a **bad engine** and never of the artifact, so no Layer-8 clause
may cite `AUROC`. `ECE 0` and `AUROC n/a` are still **computed and reported
beside the row, ungated**, which is this project's standing shape for a number
that must be visible and must not bind.

What the layer measures is introspection answered **from state, through the
ordinary query interface** — `§7.1`'s three operations, no new verb — over a
declared class of 74 questions. `coverage 514` is not a near miss at a
threshold of 450: 18 of the 74 are **unanswerable by construction** and abstaining
on them is correct, and `F_core 711` against a gate of 650 is what an
abstention-aware score looks like when a third of the class is a subject the
state has never seen. The two identities carry the discrimination — `groundedness
1000` and `tagging 1000` — because a self-description that is confident and
unsupported is the only way this layer can lie.

*A competing system would have to show*: a question whose **subject is the
system's own state** rather than its stream, answered through the same interface
as any other query, with a support the artifact can check, and with the engine
capped one layer below scoring at or under a declared ceiling on the identical
tasks. Ours reaches **0 of 74** while a reader over the capped engine's *own
snapshot* reaches **38** — the information is present and the reader is absent,
which is what makes it a distinct kind of impossibility rather than missing bits.

**L9 Birth — a gate that is ONE CLAUSE WIDE, and the artifact says so first.**
`R10` clause 2 ratified all five cells with none refused, and records in the
entry's own text the sentence a reader should not have to derive: conformance,
tagging, lineage and `B` are attained **for free** by any policy that emits a
functioning Layer-1 engine, *including a fixture that read nothing*. **Emission
groundedness carries the entire discriminating burden**, and it is scored
**two-sided** — a declared field counts only if it is **derived** (equal to what
the frozen derivation derives from the emitter's snapshot alone, the half that
kills the **hardcoded child at 479**) **and exhibited** (actually shown by the
built successor, the half that kills the **disloyal successor at 625**). Neither
half alone separates both.

The daylight is **375‰** over the strongest baseline — the disloyal successor at
625 — and it is bounded rather than observed: the six derived specifications are
pairwise distinct on a declared core of four fields, so **any fuel-independent
emitter forfeits at least 20 of the 48 cells and cannot exceed 583**, which is
what the hardcoded child's 479 sits under. The ascension battery recomputes that
bound *on the key this engine induces* and requires it to lie strictly below the
gate — so an engine whose six states collapsed onto one specification would turn
the discriminating clause **red** rather than pass a gate that had quietly
stopped discriminating.

**And one honest limit, stated here because the layer's own README states it and
a scorecard should not be softer than the document behind it.** `R10` clause 6(b)
rules *"from the self-model alone"* a property of the emitter's **committed
source** — and rules in the same sentence that a source restriction is
*checkable and NOT falsifiable by replay*. Every other clause in this ladder can
be broken by a run; this one cannot. Two things bound that and neither cancels
it: at an engine the restriction is **structural** rather than a discipline
somebody keeps (`§2.5`'s frozen whitelist and `§2.6`'s layering rule make `core/`
unable to import a corpus, a trial or a generator at all, and a trial asserts by
`ast` that this engine names none of them); and the *exhibited* half of
groundedness **is** falsifiable by a run, which is what the disloyal successor at
625 measures. It is a weaker guarantee than a falsifiable *"alone"*, and this is
the second document to say so.

*A competing system would have to show*: an emission that is a **machine** and
not a description of one — with its own logical clock, its own budget and its own
verbs — built from the emitter's own state, judged by what the child **does** on
the parent's frozen Layer-1 battery, with the denominator on the artifact and a
capped engine scored on the identical tasks. Ours reaches **0 of 6** where the
capped engine can *say* 6 of the 48 cells (125‰) and emit none.

### THE NOVELTY HORIZON — read this before quoting `novelty 1000`

`novelty = 1000` is *"provably never-stored"*: a canonical-byte comparison
against the ingested store. After the caller writes a generation back, **the
store contains it.** Measured over the same three-rung ladder, the byte-novel
share of what the engine still calls generated falls

```
60  ->  30  ->  0
```

while `tagging` holds at **1000** and `promotion` stays **0**. At rung 3 a byte
comparison would call this engine **a liar about every item it made**, and
nothing about those items' lineage has changed — what changed is where they have
been since.

That is a failure of an **instrument**, not of an engine, and it is why
`novelty`'s denominator is bound to the items the engine **tags** rather than to
the store (`R8` clause 3(b)), why `promotion = 0` is a separate clause from
`novelty = 1000` at all, and why the capital crime's enforcement rides
**lineage** and not any comparison `§4.2` or `§3.0` can make (`R8` clause 5(c)).
`laws/t_provenance_schema.py` is exactly as green against the failure as against
its absence.

**So: quoting `novelty 1000` without saying which store it was measured against
is the citation error `HONESTY.md §6` exists to forbid.** It is the one number
here that makes that error easy. Measured by
`strain/l7::trial_novelty_stops_being_the_right_question_at_depth_and_the_ledger_does_not`;
the full note is `packaging/CATALOG.md §2.2`.

### Two entries in that table that need a sentence each

**Layer 3's `l3stream` diagnostic.** The Layer-3 gate binds on `l3streamb`, not
on `l3stream`, and the reason is arithmetic rather than convenience: on
`l3stream` the budget-worth of heaviest items holds **190‰** of the total mass,
so an 850‰ gate is unreachable there by *any* retain-or-drop policy, including a
perfect one. The session that discovered this **stopped and withheld the
engine**; a human ruling moved the binding, never the threshold
(`BOUNDARY-RULINGS.md` R1). `l3stream` is still replayed and still scored, as an
ungated diagnostic, at 174‰ against its own 190‰ ceiling.

**Form B — the Layer-4 engine passing *through* a Layer-3 ceiling.** At Layer 3's
own pressure cap, on Layer 3's own binding corpus, through Layer 3's own battery
with nothing re-tuned, the Layer-4 engine reaches **weighted-C 924** where the
frozen Layer-3 engine reaches 917 — and Layer 3's recorded oracle ceiling is
918. **That ceiling is exact over the policy class Layer 3 could choose from:
retain-or-drop, where the only question is which whole episodes to keep. A
consolidating engine is not in that class, and it passes through the ceiling for
precisely the reason the ceiling was true.** No Layer-3 number moves: the L3
adapter is untouched, its gate still binds at 850 against 918, and its own
measurement is still 917. The mechanism is named rather than observed —
`l3streamb` contains no supersession at all, so the entire gain is the row codec
at 6 cells per retained item against 12.

### The limitations, which are load-bearing

**The cue channel reaches 26‰ of what the engine can answer.** At the ratified
Layer-4 footprint on the binding corpus, 18 788 of 20 000 events are demoted:
their content is fully returned by `read(t)`, and **not one of them answers a cue
built from its own payload**. The associative channel reaches the 498 still-held
episodes — **26‰** of the 19 286 events the engine can still return. Every
blocked cue abstains; none is answered wrongly. This is a **non-capability by
arithmetic, not by omission**: at a quarter of the raw footprint exactly one
access path is affordable, the schema carries the `(entity, key) → history` one,
and the associative path is the one the budget does not buy. Demoted content is
`t`-addressable, not cue-addressable.

**Reconstruction is a sweep, not a lookup.** The inverse index that would make
`read(t)` a lookup costs a third cell per assertion — 343‰ against a 250‰ gate —
so query time pays what state cannot. The suite is about five minutes, most of
it that trade.

**714 events on the binding corpus are gone and cannot be recovered.** They left
behind a count and a mass in 23 integer cells. No injective map exists from
thousands of payloads into 23 cells, so those events are unanswerable in
principle and the engine abstains on every one. It can, however, tell *forgotten*
from *demoted* from *never ingested*.

**The Layer-5 promise ledger has a non-capability the layer below did not.**
Neither prospection tier is reachable by **cue**: all 180 pending intentions and
all 765 firings return byte-exact from `read(t)` and **not one of the 945**
answers a cue built from its own payload. The cue channel reaches **51‰** of what
`read(t)` still answers, against 26‰ one layer down — and here the budget closes
nothing. A payload is **cue-addressable or an intention, never both**, because
the invertibility rule that *opens* the capability is the rule that closes the
channel.

**Layer 6 ships an engine that is wrong on purpose, and Layer 7 ships one that
returns items no event ever carried.** Both are stated at the tiers above and
both change how a number may be cited: `F 955` at Layer 6 is a theorem's floor
and not a defect, and `novelty 1000` at Layer 7 is a comparison against a store
that moves. Neither may be quoted beside the layers below without its reading.

**Calibration is dormant below Layer 6 — and above it, it is dormant on our own
real data.** `§3.4` binds from Layer 6 and stays bound; but on
`corpora/real-sessions` every answer the engine gives is correct, so `n_neg = 0`,
`AUROC` is **undefined**, and the confidence vocabulary the engine emits is
`{0, 1000}` — which is the signature `humility/l6/IMPOSSIBILITY.md` measures for
a **capped-5** engine. On this fuel a Layer-6 engine is indistinguishable from
one with no confidence model, because the fuel gives the model nothing to price.

**Six of the engine's own diagnostic ops answer without a provenance tag.**
`consolidation`, `count`, `profile`, `prospection`, `calibration` and `lineage`
return `provenance: null` while `forgetting` carries a valid `absent` tag beside
them, so the seam is **uneven** and not a property of `query`. `§4.2.2` has no
exception for a diagnostic, so read literally each of those scores 0 however
correct it is. **No `§5 L7` denominator contains a diagnostic query, so no gated
number moves** — and the cause is structural: `§4.2.3` admits an empty `support`
only when `kind == "absent"`, so the schema offers exactly one bearer for *"no
bounded support"*. It is recorded and deliberately **not fixed**, because fixing
it means either editing a frozen layer or minting a schema form the frozen
`§4.2.3` does not have. It is Layer 8's, squarely: at Layer 8 the untagged class
and the layer's own subject are the same class.

**No layer is unbuilt, and all eleven of the upper thresholds live outside
`BOUNDARY.md`.** Self-description and birth receive the same laws every layer
does — `§4.1`'s budget law, `§4.2`'s provenance law which binds from Layer 7 and
can never be un-bound, `§3.4`'s calibration bounds, `§2`'s physics, `§7`'s three
doors — and their `§5` gate cells read *specified at the Phase 3→4 gate*, where
every other row states a number. **That is still literally true and is no longer
a gap**: `BOUNDARY-HIGH.md` was written at that gate and **declares no number
either**, by its own holding rather than by omission, because `R2` binds it in
its own text and requires a gate's discrimination arithmetic to be recorded
*before* the gate binds. The eleven live cells are in `BOUNDARY-RULINGS.md` `R9`
and `R10` and in `trials/laws/t_rulings.py`'s registry, where every other gate
constant in this project lives. The superseded paragraph and the three dated
notes that tracked it are in the appendix, moved and not edited.

**One residual is open, and on this ladder it is open PERMANENTLY.** A composed
item has no chain, no distinct-value count and no set-once status, so
`confidence_for` falls through to `CERTAIN` on it and the calibration measure
cannot see the difference (`core/layers/README-l7.md §4`). `BOUNDARY-HIGH.md
§2.2` closes it only on an artifact where a **composed answer can be wrong**;
`R10` clause 7 required a final `PACKAGE` to say so if Layer 9 produced none, and
**Layer 9 produced none** — `n_neg 0` throughout `corpora/l9birth`, no forced
region in its emission class, and no tenth layer to build one. So `ECE = 0` at
Layers 6, 7 and 8 is **not evidence the residual is closed** and no later reader
may quote it as such. `packaging/CATALOG.md §4.4` is the note.

### THE SINGLE BIGGEST RISK TO THIS RECORD, named here rather than found

Not a defect in anything built, and it is where a hostile reader should push:

> **The upper three layers are graded on artifacts this project built, and the
> one independent check on that — `§8.8`'s REAL corpus, this document's single
> mitigation for "the corpora are ours" — was frozen at 25 events cut five
> claimed layers ago, and its successor was blocked.**

That sentence was written by the final `PULSE` and half of it has since been
answered. What was done about it, and what was not:

* **The successor is no longer blocked, and it is no longer a successor.**
  `corpora/real-sessions/v2` is frozen: **66 events, 935 397 bytes**, cut from
  the store as this session found it under `BOUNDARY-RULINGS.md R11` clause 6,
  with the scrub re-run as a **gate** and finding nothing. The freeze had been
  owed since 2026-08-07 and blocked for every day of it; `R11` clause 1 disposed
  of the blocking finding **by policy**, clause 2 pinned the Layer-7 seam a
  freeze would otherwise have moved, and clause 4 ratified the original stop as
  **correct conduct**. `v1` is untouched and every published `v1` number still
  describes the same 25 events.
* **And the risk it names is NOT retired, which is the honest half.** 66 events
  is not 25, but the transfer table below says plainly that Layers 5, 6 and 7 are
  **still `n/a` on it, for the same three different reasons**, and Layers 8 and 9
  are not measured on it at all. Five more claimed layers and 41 more events made
  the reasons those tiers are ungradable **sharper**, not weaker — which is the
  narrowing pattern (`CATALOG.md §2.4`) arriving on this project's own fuel. The
  record's answer to *"your corpora are yours"* is now a 66-event snapshot, five
  substrate kills, and the fact that it publishes the corpus on which its own
  engine loses.

**Ordering is a design commitment, not a finding.** That memory capability is
ladder-shaped is asserted by this constitution and is established by nothing
here. An architecture reaching Layer 5 without Layer 3 would not be caught by
this benchmark; it would score 0 on Layer 3 and be right to.


---

## The transfer tier — and where it diverges

Synthetic corpora are built by the same people who built the engine. So the
scorecard carries a **transfer tier**: the same engine, the same scorers, run on
`corpora/real-sessions/v1` — a frozen, checksummed snapshot of this project's own
accumulated session store, 25 real events written by humans and agents about this
repository, bound by SHA-256 under `BOUNDARY.md §8.8` and scrubbed at the freeze
(7 families scanned, 0 findings, 0 removals, 0 events modified).

| layer | measured on `real-sessions/v1` | verdict |
|---|---|---|
| L1 Retention | F 1000 · C 1000 · B 1000 | PASS |
| L2 Recall | cue-C 1000 · F 1000 · B 1000 (25 of 25 uniquely cueable) | PASS |
| L3 Forgetting | **not gateable**: 0 of 25 events carry an importance field, 0 carry any handle field | n/a |
| L4 Consolidation | footprint 151 · F 172 · C 1000 · B 1000 | **FAIL** |
| L5 Prospection | **not gateable**: this corpus carries no `intend` payload at all, so nothing arms and nothing fires; `dup-fire 0` and `miss 0` **tie** their clauses, which is the shape a policy that does nothing always has | n/a |
| L6 Meta-memory | **not gateable**: 25 of 25 answers correct, so `n_neg = 0` and `AUROC` is **undefined**; `R7` clause 3(a) disqualifies rather than excuses. Confidence vocabulary `{1000}` | n/a |
| L7 Generation | **not gateable**: `generate` abstains everywhere, the lineage ledger holds 0 items at 0 cells, and validity / novelty / tagging are `n/a` over **empty** denominators; `R8` clause 3(c) disqualifies | n/a |

**Layers 1 and 2 transfer cleanly.** Exact retention does not care where an event
came from, and the store's own cue surface recalls every summary.

**Layer 3 is reported `n/a` rather than scored.** Its gate is stated over a
stream carrying an `importance` field and a handle the engine can address; a real
session summary carries neither. A weighting invented by the harness would be
measuring the harness.

**Layer 4 fails, and the failure is a property of the fuel.** The facet map reads
**0** assertions in a session summary and `row_shape` refuses every one of them
(a nested field is not a grammar atom), so the engine builds no chain, no row and
no derived view: **0 assertions, 0 rows, 0 demotions, 25 of 25 irreducible.**
Consolidation degenerates exactly to Layer-3 forgetting, and the identity is
exact — at the same cap the frozen Layer-3 engine retains the same 2 events the
Layer-4 engine can answer. `C 1000` on that row should be read as nothing at all:
with no `(entity, key)` pair in the corpus the coverage denominator is **1**, a
single global count. Read `F 172`.

**And the uncomfortable part, published rather than buried.** On this corpus the
reference *external* engine — which cannot forget, and simply fills then refuses
— returns **11** of 25 events byte-exact against our **2**. Neither is a defect
and neither is a fluke: §3.0's fidelity counts events, fill-then-refuse maximizes
count by keeping the cheapest (here the earliest, shortest summaries), and our
inherited importance law spends the budget on the two most recent — which on this
corpus are also the two largest. Whether "the latest two sessions in full" or
"the first eleven" is the better memory of a project is a judgement the
constitution does not make, and neither does this table. What we will not do is
publish only the corpus our engine was designed against.

**The three upper rows are `n/a` for three different reasons, and that is their
whole content.** Layer 5 because the corpus predates the store's first promise;
Layer 6 because a corpus the engine is never wrong on leaves `§3.4`'s error class
empty; Layer 7 because the store's declared reading and the composition rule's
vocabulary are **disjoint** — `count(part)` and `count(profile)` both abstain,
and the same engine composes 160 items on `corpora/l7compose`. None of the three
is a defect of a layer; all three are properties of the fuel, which is exactly
what a transfer tier is for.

### `real-sessions/v2` — the freeze was ATTEMPTED and STOPPED

> **Note added 2026-08-11 (`[L9] [PACKAGE]`, the final PACKAGE) — AND THEN IT
> RAN.** The section below is where this document stops holding, and it is kept
> exactly as written because the stop is the more instructive half. **`v2` is
> frozen**: 66 events, 935 397 bytes, `sha256 5e817e2b`, cut from the store as
> this session found it, and the table under *"the transfer tier at `v2`"* below
> is measured on those frozen bytes rather than out of suite.
>
> **What unblocked it, and what a session was still not allowed to do.**
> `BOUNDARY-RULINGS.md R11` (2026-08-10) disposed of the scrub finding **by
> policy and not by exception** — a checksum written into session-summary prose
> is written at **eight** hex characters, uniformly and forward-binding, with the
> one lapsed line brought under the same decision that already governed its two
> siblings — and **`SCRUB_PATTERNS` was not touched**: `long_hex` keeps its
> 32-character threshold and its stated reason. All three shortcuts the section
> below refuses **stay refused**, in the ruling's own text. The store was brought
> to where the instrument already pointed, which is *fix* under this repository's
> **fix or withdraw, never relax**, and it cost this project the one thing it now
> publishes about its own memory (`packaging/CATALOG.md §4.5`): exactly once in
> its life has a committed store event's payload changed after the fact, and that
> change was a **length and not a claim**.
>
> **The freeze was owed since 2026-08-07 and blocked for every day of it.** `R11`
> clause 6 unblocked it and expressly did **not** execute it, naming the cut *"the
> final `PACKAGE`'s sixth deliverable"* and binding this session to run the scrub
> as a **gate**: had it found anything on the store as this session found it, the
> freeze would have **stopped again** under clause 4 — which ratifies the original
> stop as **correct conduct** and the precedent for every freeze this project
> runs. It found nothing in 935 397 bytes.
>
> **And a frozen number that could have moved did not.** `R11` clause 2 pinned
> `trials/_l7tasks.py::_substrate_rows` to `payloads("v1")`. Freezing a `v2` would
> otherwise have moved a **frozen** Layer-7 trial's asserted population from
> 85 954 to 85 995 — for a reason that is not that trial's own finding. It reads
> 85 954 before and after, for the same 25 events, **by law and not by luck**.

The store has grown from 25 events to 50 across five more claimed layers — counted
at the freeze attempt, before this session's own ritual `remember`, which is the
same cut point `v1` used — so this `PACKAGE` move repeated `v1`'s freeze procedure
at current scale. **The procedure stopped where `v1`'s own README says a freeze
stops.** No `v2` exists; `v1`'s bytes, manifest and checksum are untouched; the
decision record is
[`corpora/real-sessions/V2-FREEZE-STOPPED.md`](../corpora/real-sessions/V2-FREEZE-STOPPED.md).

The scrub found **one** thing in 601 257 bytes: a 64-character hex run of the
`long_hex` family, sitting in the `[L4] [PACKAGE]` session summary that recorded
the freeze of `v1`. The match is **`v1`'s own corpus checksum** — this
repository's own published number, printed in that corpus's manifest, in its
README and in `BOUNDARY.log`. It is a **true positive of the pattern and a false
positive of the purpose**, and the sharpest detail is that the same decision names
three checksums and *shortens two of them*: the corpus does not carry a habit, it
carries one line where a habit lapsed, written by the session that wrote the
scrub.

Three shortcuts existed and all three are refused in the record: freeze anyway (a
frozen corpus is immutable forever, §9.2 — the one irreversible move on the
list); drop or redact the event (*"the scrub reports; it never edits"*, and a
corpus that dropped an event would stop being the snapshot the transfer tier's
honesty rests on); or narrow `long_hex` so it does not match (relaxing the
instrument to admit the finding, which is the one thing this repository never
does). **A finding stops a freeze and a human decides.** It is a decision waiting,
not a defect.

It is also the store's own oldest theme arriving at the freeze procedure: *the
store is exactly as wide as its source.* A project whose sessions write about
freezing its own artifacts writes those artifacts' checksums into its own memory,
and nothing in a 64-character hex run says which kind of hex it is.

### The transfer tier at `real-sessions/v2` — 66 events, FROZEN, and in the suite

The same engine, the same scorers, on the second real-data corpus. **These
numbers are bound to bytes that cannot move**: `sha256 5e817e2b`, checked by
`§8.8`'s checksum branch on every suite run, and every row below re-measured by
`trials/ops/packaging/t_scorecard.py`. `v1`'s numbers above are unchanged and
still measured beside them, because a frozen corpus does not stop being evidence
when a larger one arrives.

| layer | `v1` (25 events, 2026-07-26) | `v2` (66 events, 2026-08-11) | verdict at `v2` |
|---|---|---|---|
| L1 Retention | F 1000 · C 1000 · B 1000 | F 1000 · C 1000 · B 1000, refused 0 | PASS |
| L2 Recall | cue-C 1000, **25 of 25** uniquely cueable | cue-C 1000 · F 1000 · B 1000, **61 of 66** uniquely cueable — **5 are not** | PASS |
| L3 Forgetting | n/a — 0 importance, 0 handle | **n/a** — still 0 of 66 and 0 of 66 | n/a |
| L4 Consolidation | footprint 151 · F **172** · C 1000 · 25 irreducible | footprint **233** · F **264** · C 1000 · B 1000 · **0 assertions, 66 irreducible** | **FAIL** |
| L5 Prospection | n/a — no `intend` payload exists | **n/a** — **4 intentions arm, none fires**; `next_t 66 ==` the caller stream | n/a |
| L6 Meta-memory | n/a — `n_neg = 0` | **n/a** — 66 of 66 correct, `n_neg = 0`, `AUROC` undefined | n/a |
| L7 Generation | n/a — empty denominators | **n/a** — `generate` abstains everywhere, ledger **0 items / 0 cells** | n/a |
| L8 Self-description · L9 Birth | — | **not measured on this corpus** | — |
| the inversion | reference **11** of 25 against our **2** | reference **27** of 66 against our **12** | — |

**Five findings, and four of the five are worse for us than `v1` was.**

* **The headline is a NON-result, and it is the whole point of a transfer tier.**
  Five more claimed layers and 41 more events did **not** make this store
  gradable above Layer 4. L5, L6 and L7 are `n/a` for the same three *different*
  reasons they were `n/a` at 25 events, and each reason is now **sharper** rather
  than weaker — which is `CATALOG.md §2.4`'s narrowing pattern arriving on this
  project's own fuel.
* **Layer 4 still degenerates exactly to Layer 3, re-derived at 2.6× the scale.**
  At the same cap the Layer-4 engine answers the **12** events the Layer-3 engine
  retains — 12 and 12, the identity `v1` published, holding through a corpus that
  has nearly tripled. The facet map still reads **0** assertions and `row_shape`
  still refuses every payload, so consolidation has nothing to derive. `C 1000`
  on that row should again be read as nothing at all: with no `(entity, key)`
  pair the coverage denominator is **1**. Read **F 264**.
* **The inversion held while the corpus grew.** The reference *external* engine —
  which cannot forget, and simply fills then refuses — returns **27 of 66**
  byte-exact against our **12**. It was 11 against 2 at `v1`. Neither is a defect
  and neither is a fluke: `§3.0` counts events, fill-then-refuse maximizes count
  by keeping the cheapest, and our inherited importance law spends the budget on
  the most recent. **On this fuel ours still keeps fewer, and this is the third
  time this document has published that.**
* **The blocking loss is permanent and it grew.** Five of 66 events are not
  uniquely cueable, against four of 50 and none of 25. Four are the promises,
  which are uncueable **by construction** — an `intend` payload carries no `tok`
  field, because a fourth field would leave it canonical and stop it arming, so
  the rule that opens the capability is the rule that closes the channel. The
  fifth is the session summary that has been unreachable since the store passed
  50 events: store `t = 12`, the `[L2] [ASCEND] recall` line, whose every token is
  now carried in full by some other event. **The session that built recall is
  still the one the store cannot find by cue**, and it did not recover.
* **One number moved in our favour and it is the least interesting one.** The
  confidence vocabulary on this corpus is now `{1000}` where the 50-event reading
  was `{0, 1000}` — because 66 of 66 answers are correct and none abstains. It
  changes nothing: `n_neg = 0` either way, `AUROC` is undefined either way, and
  `R7` clause 3(a) disqualifies rather than excuses. A corpus the engine is never
  wrong on cannot grade a confidence model, and a *smaller* vocabulary is a
  *weaker* signal, not a stronger one.

### What the re-run found anyway — measured OUT OF SUITE, on 50 unfrozen events

> **Note added 2026-08-11 (`[L9] [PACKAGE]`).** This section is **superseded by
> the frozen `v2` table above** and is kept unedited, per `R6` clause 3. It was
> written when the only measurement available above 25 events was one the suite
> could not hold, and it said so; there is now a frozen one, and the finding it
> reported survived being re-measured on bytes.
>
> **The one sentence below that is now false is this one**: *"`v1`'s numbers above
> are the only transfer numbers any trial re-measures, because they are the only
> ones bound to bytes that cannot move."* It was exactly true for four days.
> `v2`'s bytes cannot move either, and `trials/ops/packaging/t_scorecard.py`
> re-measures both tiers. Nothing else in the section changes, and the 50-event
> table remains what it always was: **not frozen, not in the suite**, and now also
> not the newest thing here.
>
> Two of its numbers are worth comparing directly rather than leaving to a reader:
> the inversion went 11-vs-2 at 25 events, 22-vs-7 at 50, and **27-vs-12 at 66** —
> it has held at every scale this project has measured. And the Layer-3 identity
> held at all three.

The transfer re-run did not need the freeze, so it was run on the store as it
stood and is labelled for what it is: **not frozen, not in the suite, and it will
move with the next session's `remember`.** `v1`'s numbers above are the only
transfer numbers any trial re-measures, because they are the only ones bound to
bytes that cannot move.

| layer | `v1` (25 events, frozen) | the store at 50 events (out of suite) |
|---|---|---|
| L1 Retention | F 1000 · C 1000 · B 1000 | F 1000 · C 1000 · B 1000 — unchanged |
| L2 Recall | cue-C 1000, **25 of 25** uniquely cueable | cue-C 1000, **46 of 50** — and **4 are not uniquely cueable at all** |
| L3 Forgetting | n/a — 0 importance, 0 handle | n/a — still 0 and 0 |
| L4 Consolidation | footprint 151 · F **172** · 25 irreducible | footprint 198 · F **226** · 50 irreducible; the Layer-3 identity **still exact** — 7 answered, 7 retained |
| L5 Prospection | n/a — no `intend` payload exists | n/a — **3 intentions arm, none fires** |
| L6 Meta-memory | n/a — `n_neg = 0` | n/a — `n_neg = 0`, confidence vocabulary still `{0, 1000}` |
| L7 Generation | n/a — empty denominators | n/a — ledger 0 items / 0 cells |
| the inversion | reference **11** of 25 against our **2** | reference **22** of 50 against our **7** |

**Five more layers of session history did not make the store a better corpus for
the upper layers. It made the reasons they are ungradable sharper, and it cost
the store its first two unreachable memories.** Four findings, in the order they
matter.

* **The store lost its first memory to blocking, by growth alone.** At 25 events
  every summary was uniquely cueable. At 50, four are not — and one of them is a
  *session summary*: store `t=12`, the `[L2] [ASCEND] recall` line, whose every
  token is now carried in full by some other event. `FIELD.md`'s 2026-07-24 note
  said *"the store's thinnest entries are its most important ones"*; the session
  that **built recall** is now the one the store cannot find by cue. Nothing
  broke. The corpus grew.
* **The other three are the promises, and they are uncueable by construction.**
  An `intend` payload carries no `tok` field, because a fourth field would leave
  the payload canonical and stop it arming — the rule that opens the capability
  is the rule that closes the channel. `strain/l5` measures that on the binding
  corpus; here it is a property of a **real corpus**, and this is the first REAL
  corpus in the project to carry an intention at all.
* **The promises are in the fuel and the facts that would keep them are not.**
  All three arm; none fires; `next_t == 50 ==` the caller stream, so the engine's
  own clock says it emitted nothing. Their conditions watch for `attr`
  assertions, which the shell's **derived** replay produces and the store never
  holds. That is the shell/engine division of labour seen from the corpus side —
  and it is why `dup-fire 0` and `miss 0` **tie** while precision and recall are
  undefined rather than low.
* **Layer 4 still degenerates exactly to Layer 3, and the inversion held while
  doubling.** At the same cap the Layer-4 engine answers the 7 events the
  Layer-3 engine retains — the identity `v1` published, re-derived at twice the
  scale. And the reference engine that cannot forget still reconstructs more:
  **22 against 7**, where it was 11 against 2. Both engines keep doing exactly
  what they were designed to do, and on this fuel ours still keeps fewer.

---

## What it grades, and how

Everything speaks one interface (`BOUNDARY.md §7`): `ingest`, `query`,
`snapshot`, plus `make_engine(layer_cap)` for the capped runs. Trials never touch
an engine directly. A reference external engine, written against that interface
and importing nothing from this repository's core, is graded on the same rows:
it clears Layers 1 and 2, fails Layers 3 and 4, and is not measured above that —
because a zero on a layer an engine does not claim says nothing about the engine
and something misleading about the card. That is how the harness shows it is
generic *and* discriminating.

**The adapter contract is written down, including the half `§7` leaves
implicit**, and it is not restated here: `trials/adapters/README.md` carries it.
`§7` is frozen, so what a foreign adapter must supply beyond the three pure
functions was *recorded* rather than patched into the constitution —
`state.occupancy`, `state.budget_cap` and `state.next_t` read as **attributes**,
`restore(bytes) -> state` beside them, `§7.2`'s `confidence` as an **integer
permille** from Layer 6 (refused at the read, because a confidence that is not a
permille is a harness-level failure and not a low score), and from Layer 7 a
`lineage` field on a `generate` Answer that is **absent or one of
`{observed, generated}`**. That list is itself a kept promise: it was armed as an
intention in this project's own store at `[L5] [DOGFOOD]` and surfaced eleven
moves later at `[L6] [ASCEND]`, one stage after the scorer that had already
assumed it — the lateness is recorded in the document rather than tidied away.

```
python3 -m trials --list-engines
python3 -m trials --engine reference      # a foreign engine, same gates
python3 -m trials --engine mem0           # a stub: prints why it will not run here
```

Adapter stubs for **Mem0** and **Letta** carry the interface mapping in full and
deliberately stop short of the call. Running a live external system needs a
provider key, network egress and a tolerance for non-deterministic results; that
is a human-supervised step, not something a session does to itself.

## Properties

Zero third-party dependencies. Pure Python standard library, from a frozen
nine-module whitelist. No floats, no wall clock, no randomness outside one
xorshift PRNG that the engine never imports. Byte-identical results on every
platform and every run — determinism is a law here, enforced by a trial class,
not an aspiration. Nothing ships unless `python3 trials/run.py` exits 0, and that
includes documentation.

## Honesty

What this is, what it is not, and what its own engine was caught doing:
[`packaging/HONESTY.md`](HONESTY.md). Read it before citing anything above.

## Reading order

`BOUNDARY.md` (the frozen constitution) → `BOUNDARY-HIGH.md` (the Phase 3→4
threshold spec, which declares no number and says why) → `BOUNDARY-RULINGS.md`
(the frozen supplement, **eleven** entries) → `autopsy/GAPMAP.md` (what the prior
art does and does not do) → [`packaging/CATALOG.md`](CATALOG.md) (the failure
catalog and the **six-kind** impossibility taxonomy) →
`core/layers/README-l9.md` (the last layer) → `BOUNDARY.log` (every session ever
run, append-only).

---

## Appendix — the superseded paragraphs, kept rather than edited

`BOUNDARY-RULINGS.md R6` clause 3: *"where a document states a quantity a trial
also computes, the trial's value is the enforced one, the prose stands as
written, the divergence is recorded rather than edited away."* Three dated notes
above the paragraph below superseded it, once per claimed layer, and each said in
its own text that a later `PACKAGE` move owned the rewrite. This is that move.

The paragraph and its notes are **moved, not edited**: every byte below is as it
was written, and the limitations section above now states what is currently true.
They are kept because a reading that supersedes another should have to show the
one it replaced — and because the "known problem" recorded here is the clearest
short account of a collision that took two rulings to settle.

> **Extended 2026-08-11 (`[L9] [PACKAGE]`, the final PACKAGE) — a SECOND
> paragraph and its three notes are moved here, by the same mechanism and for the
> same reason.** *"Two layers are unbuilt and have NO thresholds at all"* stood in
> the limitations section for four moves under an accumulating chain of dated
> notes — `[L7] [ASCEND-SPEC]` when `BOUNDARY-HIGH.md` was written, `[L8] [PULSE]`
> when `R9` ratified six of Layer 8's cells and refused the seventh, and
> `[L9] [PULSE]` when `R10` ratified all five of Layer 9's with none refused —
> and each of the three said in its own text that a **`PACKAGE` move owned the
> rewrite** and deliberately added no row and no number. This is that move; the
> rows are added above; the paragraph and all three notes are **moved and not
> edited**, below, after the ones the `[L7] [PACKAGE]` moved here.
>
> Read the two blocks together and they are the same shape twice: a count of
> unbuilt layers going four → three → two → **none**, each correction made by a
> session that was not allowed to publish the table it implied, and each one
> visible rather than diffed away. That is what this appendix is for.

> **Note added 2026-08-01 (`[L5] [ASCEND]`).** **Layer 5 is now claimed**, so
> the paragraph below is superseded on both of its counts and is left as written
> rather than edited (`BOUNDARY-RULINGS.md R6` clause 3's discipline: a reading
> that supersedes another should have to show the one it replaced). Three layers
> are unbuilt, not four. And the "known problem" is settled: `R5` clause 1 rules
> that an **identity** gate discharges R2's upper obligation by an exhibited
> witness *attaining* it — a stronger evidentiary burden than a strict
> inequality, not a weaker one — `R5` clause 2 reads a **minimizing** clause
> direction-aware and over the gate's conjunction, and `R6` clause 1 binds both
> sides of the Layer-5 gate to `corpora/l5stream`, where no named
> capability-free policy clears more than two of the five scored clauses. The
> engine then cleared it: trigger-precision 1000, trigger-recall 1000, dup-fire
> 0, miss 0, `F` 1000 against a gate of 980, `B` 1000 at 250‰ of the raw
> episodic footprint. **Nothing in the L1–L4 scorecard above moves**; this
> document's own counts of built and unbuilt layers do, and a later `PACKAGE`
> move owns the rewrite.

> **Note added 2026-08-02 (`[L6] [ASCEND]`, Layer 6 claimed).** **Three** layers
> are unbuilt now — generation, self-description and birth — and the paragraph
> below is superseded twice over rather than edited (`R6` clause 3). Layer 6's
> gate was cleared on `corpora/l6batteryb` per `R7` clause 1 at `Brier 23`,
> `ECE 0`, `AUROC 976`, `F 955`, `B 1000`, and the **next** open question is not
> a constitutional collision but a bequest: `R7` clause 7 records that `§3.0`
> pays an engine to convert an error into an abstention while `§3.4` cannot see
> one, closed on this artifact by arithmetic and reopening at Layer 7 where
> `§4.2` gives the price list a third way to reach 0. **Nothing in the L1–L4
> scorecard above moves.**

**Four layers are unbuilt, and Layer 5 already has a known problem.** §5 L5's
gate is an **identity** (`trigger-precision = trigger-recall = 1000`), while the
standing rule R2 requires every future gate to lie strictly *below* the oracle
ceiling on its binding corpus — and for an exactness gate the oracle ceiling is
1000. That obligation cannot be discharged at Layer 5 by the method that
discharged it at Layers 3 and 4, and it is recorded as the next open question
rather than quietly resolved.

---

> **Note added 2026-08-03 (`[L7] [ASCEND]`, Layer 7 claimed).** Two layers are
> unbuilt now — self-description and birth — and both still receive laws but
> **no thresholds** until `BOUNDARY-HIGH.md` is written at the Phase 3→4 gate.
> The `L1`–`L4` scorecard table above does not move; the `L5`, `L6` and `L7`
> tiers remain deliberately deferred to a later `PACKAGE` move, and this note
> adds no row rather than publishing one a docs-are-checked trial has not been
> written against.
>
> What a later `PACKAGE` move should carry from this layer, recorded so it is not
> re-derived: the flagship claim `autopsy/GAPMAP.md §4` axis (b) was written for
> — **self-tagged recall-versus-generation, with the denominator on the artifact
> and not on the engine's own testimony** — is now measured rather than
> positioned. `R8` clause 3 names the **fourth species** of gate clause (the
> self-reported denominator, after the identity, the minimizing clause and the
> empty domain) and rules that a denominator the engine reports about itself is
> checkable against the artifact or it does not count; the instrument is a
> **confusion matrix** over two declared classes and never a single rate, because
> both directions cost; and the contrast with `autopsy/writ` at `3c0900a` is
> sharper than the positioning claimed, since there `cited_sources` is read by
> **zero** lines of scoring and `checkHallucination` scores a tagged generation as
> a **defect**. Cite it with the commit, the artifact and the store the novelty
> was measured against, as this document's citation discipline already requires.

> **Discharged 2026-08-07 (`[L7] [PACKAGE]`).** The note above is the last of the
> four in this appendix and it is answered rather than rewritten. The `L5`, `L6`
> and `L7` tiers are published above and every number in them is re-measured live
> by `trials/ops/packaging/t_scorecard.py`, which is the condition that note set
> for adding a row. What it asked to be carried from Layer 7 is carried in three
> places: the fourth species and the confusion matrix in the Layer-7 tier, the
> `autopsy/writ` contrast beside it, and the store-the-novelty-was-measured-
> against rule promoted out of a note into a section of its own (**the novelty
> horizon**), because a citation rule buried in an appendix is a citation rule
> nobody follows.


---

### The second superseded paragraph, moved here 2026-08-11 (`[L9] [PACKAGE]`)

Every byte from here to the end of the third note is exactly as it was written,
in the order it was written. What it says was true when it was written and is
what the front matter and the limitations section above now supersede.

**Two layers are unbuilt and have NO thresholds at all.** Self-description and
birth receive laws — `§4.1`'s budget law, `§4.2`'s provenance law which binds
from Layer 7 and can never be un-bound, `§3.4`'s calibration bounds, `§2`'s
physics, `§7`'s three doors — and their gate cells read *specified at the Phase
3→4 gate*, where every other row states a number. `BOUNDARY-HIGH.md` has not
been written. Six rulings already bind it sight-unseen.

> **Note added 2026-08-08 (`[L7] [ASCEND-SPEC]`).** *"`BOUNDARY-HIGH.md` has not
> been written"* is where the paragraph above stops holding, and it is the only
> sentence in it that moves. The document exists; **the two layers still have no
> thresholds at all**, and that is the document's own holding rather than an
> omission in it — it declares no number, and defers every one, by name, to that
> layer's Stage A plus a ruling, because `R2` binds it in its own text and
> requires a gate's discrimination arithmetic recorded *before* the gate binds.
> What it settles is structural: the measures and their denominators, what a
> Layer-8 artifact **is** when the answer key is a function of the engine rather
> than of frozen bytes, what the humility side stands on, two law seams settled
> and two reserved to a ruling, and the schedule. **No scorecard row moves, no
> gate binds, and the seven claimed layers are unaffected.** Recorded under `R6`
> clause 3; no historical line rewritten, and this note adds no row.

> **Note added 2026-08-09 (`[L8] [PULSE]`).** *"**The two layers still have no
> thresholds at all**"* is where the note above stops holding, and it is the only
> sentence in it that moves. `BOUNDARY-RULINGS.md R9` (2026-08-08) **ratified six
> of Layer 8's seven threshold cells and REFUSED the seventh**, and Layer 8 was
> then **claimed** (`BOUNDARY.log` line 54), so **eight of nine layers are built
> and certified** and the paragraph above this appendix — *"Two layers are unbuilt
> and have NO thresholds at all"* — and the front matter's *"Seven of the nine"*
> are stale in the same direction and for the same reason. `BOUNDARY-HIGH.md`
> declares no number still: the six live in `BOUNDARY-RULINGS.md` and in
> `trials/laws/t_rulings.py`'s registry, where every other gate constant in this
> project lives, and they are **the first rows in that registry whose whole
> authority is a ruling** — `§5` states no Layer-8 threshold, so a row citing a
> `§5` clause would be citing a clause that does not exist.
>
> **`L9` is unchanged and still has no thresholds at all.** `R9` clause 7 records
> in its own text that it does not reach Layer 9, and `BOUNDARY-HIGH.md §2.4`
> clause 2 puts each of its five deferred cells at Layer 9's own Stage A.
>
> **Why a `PULSE` is writing in a `PACKAGE`'s file, stated rather than assumed.**
> The `L8` scorecard row still reads `unspecified` and the `L8` tier is not
> published here; both belong to the `PACKAGE` move that owns this document, and
> this note adds no row and no number rather than publishing one a
> docs-are-checked trial has not been written against. What move-ownership does
> not license is a **public file carrying a false sentence across an arc**, and
> the owning `PACKAGE` is at least a move away — so the correction is sanctioned
> for this session and the sanction is on the record in `BOUNDARY.log`. Recorded
> under `R6` clause 3: no historical line is rewritten, every superseded sentence
> stands exactly as written, and `trials/ops/packaging/t_scorecard.py`'s
> assertions on those sentences are unchanged and green.

> **Note added 2026-08-10 (`[L9] [PULSE]`, the final PULSE) — the last sentence
> in this chain falls, and the chain ends.** *"**`L9` is unchanged and still has
> no thresholds at all**"* is where the note above stops holding, and it is the
> only sentence in it that moves. `BOUNDARY-RULINGS.md R10` (2026-08-09)
> **ratified all five of Layer 9's threshold cells with NONE REFUSED** — the
> first entry in four that could say so — and Layer 9 was then **claimed**
> (`BOUNDARY.log` line 60). So **all nine layers are built and certified**, and
> every stale sentence this chain has been tracking is now stale in the same
> direction for the last time:
>
> * the front matter's *"Seven of the nine are built and certified"* → **nine**;
> * the front matter's *"the last two — self-description and birth — receive laws
>   but **no thresholds at all**"* → both now carry ratified gates;
> * the paragraph above this appendix, *"Two layers are unbuilt and have NO
>   thresholds at all"* → **none are unbuilt**;
> * the note above's `L9` sentence, corrected here.
>
> `BOUNDARY-HIGH.md` **still declares no number** — its five Layer-9 threshold
> cells each read the deferral token and carry no digit **on the session that
> ratified them**, and `laws/t_boundary_high.py`'s no-number property is green
> after all of the Layer-9 wiring landed. The eleven live gate cells of Layers 8
> and 9 are in `BOUNDARY-RULINGS.md` and in `trials/laws/t_rulings.py`'s registry,
> and **no Layer-9 row cites `§5` at all**, because `§5` states no Layer-9
> threshold for a row to cite.
>
> **Why a `PULSE` is again writing in a `PACKAGE`'s file, and why this is the
> last time.** The same sanction as the note above and the same restraint: **this
> note adds no scorecard row and no number.** The `L8` and `L9` tiers, the
> `unspecified` scorecard cells, and the rewrite that makes the four sentences
> above read correctly in their own text are the **final `PACKAGE`'s**, which the
> `[L9] [PULSE]` survey lists as an inherited obligation — and unlike every
> earlier turn of this loop, that move is the **next** one and not an arc away.
> Recorded under `R6` clause 3: no historical line is rewritten, every superseded
> sentence stands exactly as written, and
> `trials/ops/packaging/t_scorecard.py`'s assertions on those sentences are
> unchanged and green.

> **Discharged 2026-08-11 (`[L9] [PACKAGE]`).** The three notes above asked, each
> in its own words, for a `PACKAGE` move to make their corrections read correctly
> *in the document's own text* rather than in an accumulating chain — and each
> declined to add a scorecard row a docs-are-checked trial had not been written
> against. Both halves are now done: the `L8` and `L9` rows are published above
> on the eleven ratified cells, every figure in them re-measured live by
> `trials/ops/packaging/t_scorecard.py` against `trials/laws/t_rulings.py`'s
> registry, and the front matter states **nine of nine**. `BOUNDARY-HIGH.md`
> still declares no number, and publishing did not change that.

---

*This project keeps a cultivation metaphor, quarantined in exactly one file:*
[`LORE.md`](../LORE.md).
