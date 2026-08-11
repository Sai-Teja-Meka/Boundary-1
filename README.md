# memtrials

**A test for whether a program's memory actually works — and a small reference
program that provably passes it.**

Internal name: *Boundary-1: Memory*. Nine levels, all nine built and certified.
Zero dependencies, no network, no API key, no model anywhere in the loop. Run it
with `python3 trials/run.py`.

---

## 1. The idea, in plain words

AI assistants forget. Tell one something today and it may have no idea tomorrow.
Ask it to hold on to a detail and it may hold the wrong one, or quietly invent
one and state it with confidence.

This project builds a test for whether a program's memory actually works —
not just whether it stores things, but whether it can find them again from a
hint, remove things on purpose without damaging what is left, boil a pile of
details into a summary it can still answer from, remember to do something later
when the right moment arrives, and know when it does not know. A test like this,
with fixed material and fixed scoring so that different systems can be compared
on it, is called a **benchmark**.

Alongside the test sits a small reference program — the thing being tested, which
this project calls the **engine** — that provably passes every level. That matters
for an unglamorous reason: it makes the test *known to be passable* rather than
merely demanding. A benchmark nothing can pass is not a hard benchmark; it is a
broken one.

Everything here runs offline, on a plain Python 3 installation, with nothing
installed. There is no model in the loop at any point: every score is computed by
arithmetic you can read, and the same inputs give the same answers on every
machine, every time.

---

## 2. The ladder: nine levels, and why the order is checked rather than claimed

Memory is not one skill, so this test does not produce one score. It is split
into **nine levels in a fixed order**, and each level asks for something the
level below it *cannot do at all*.

The project calls that ordering a **ladder**, and the word is literal rather than
decorative: once a level's code passes, it is frozen and never edited again, and
the next level's code is built on top of the frozen code beneath it. Nothing is
retro-fitted.

**Here is the part that makes the ordering mean something.** It would be easy to
write nine tests and simply *assert* that each is harder than the last. This
project does not assert it — it measures it. Every level's test is *also* run
against a deliberately handicapped copy of the program, built with the new
capability switched off, and that copy must score at or below a limit written
down in advance. If a program lacking the new capability could pass the new
level's test, the test would be measuring nothing, and the suite reports that as
a failure rather than a pass. The handicapped run has a name here — the
**humility trial** — and the limit it must stay under is the **humility
ceiling**. The mark a real program has to clear is the **gate**.

So every row below carries three kinds of figure rather than one: what the
program had to reach, what it reached, and what the level below it reached when
it was handed the very same test.

### The nine levels

*How to read the scores.* Most are given in **permille** — parts per thousand, so
**1000 is perfect** and 917 means 91.7%. Three quantities run the other way and
**lower is better**: *footprint* (how much room the compressed form takes, as a
fraction of the raw), and *Brier* and *ECE* (two standard measures of how badly a
stated confidence misses the truth).

The recurring letters: **F** = fidelity, *is what comes back correct*; **C** =
coverage, *how much of what was asked it can answer at all* (**cue-C** is coverage
on hint-based lookups; **weighted-C** counts each item by how important it was,
**unweighted-C** counts them plainly); **B** = budget, *did it ever exceed its hard
space limit*. **AUROC** asks whether the program's stated confidence actually
*ranks* its correct answers above its wrong ones — 500 is what a program whose
confidence means nothing scores.

One scoring choice runs through all of it and is worth stating on its own: **a
program that refuses to answer rather than guess is said to *abstain*, and
abstaining is scored rather than ignored.** Refusing a question that genuinely has
no answer scores **full marks — the same 1000 as answering a real one**; hedging
on a question that does have an answer keeps a little credit (100); a confident
wrong answer and an invented one both score **0**. Knowing what you do not know is
treated here as a capability, not as a failure to produce output.

Every figure below is re-measured by the test suite on each run, so a number that
drifts from the program turns the suite red.

**You can skip this table.** What this section claims is stated in full above it;
the numbers are here so the claim is checkable, not so it is understood.

| Level | The question it asks, in one sentence | Reached (passing mark in brackets) | The level below, handicapped |
|---|---|---|---|
| **1. Retention** — [detail](core/layers/README-l1.md) | Can it give back exactly what it was told, and refuse a write it has no room for instead of silently losing one? | F **1000** [=1000] · C **1000** [≥995] · B **1000** [=1000]; saved and reloaded byte-for-byte identical | — (nothing below it; this is the floor) |
| **2. Recall** — [detail](core/layers/README-l2.md) | Given a hint rather than an exact address, can it find the right memory among lookalikes? | cue-C **1000** [≥900] · F **1000** [≥950] · B **1000** | cue-C **0** [must be ≤100] |
| **3. Forgetting** — [detail](core/layers/README-l3.md) | Under ten times more material than it has room for, can it drop things on purpose and keep what mattered, without damaging the rest? | weighted-C **917** [≥850] · unweighted-C **91** [≥90] · F **1000** [≥950] · B **1000** | weighted-C **92** [must be ≤300] |
| **4. Consolidation** — [detail](core/layers/README-l4.md) | Can it compress episodes into a summary at a quarter of the space and still reconstruct the answers? | footprint **250** [≤250] · F **968** [≥900] · C **1000** [≥850] · B **1000** | reconstruction F **300–302** [must be ≤400] |
| **5. Prospection** — [detail](core/layers/README-l5.md) | Can it remember to do something *later* — firing exactly once, when a condition it was told to watch for is actually met? | precision **1000** (nothing fired that shouldn't) and recall **1000** (everything that should fire did) [both =1000] · fired-twice **0** · missed **0** · F **1000** [≥980] · B **1000** | recall **0** [must be ≤50] |
| **6. Meta-memory** — [detail](core/layers/README-l6.md) | Before it answers, does it know how likely it is to be right? | Brier **23** [≤40] · ECE **0** [≤30] · AUROC **976** [≥900] · F **955** [≥950] · B **1000** | AUROC **500** [must be ≤600] |
| **7. Generation** — [detail](core/layers/README-l7.md) | Can it assemble an answer it was never given, label it as assembled rather than remembered, and never later mistake its own output for fact? | validity **1000** · novelty **1000** · labelling **1000** [all =1000] · promoted-own-output **0/0/0** [=0, three rounds deep] · F **1000** [≥950] · ECE **0** [≤40] · B **1000** | novel *and* valid *and* labelled, all at once: **0 of 160** [must be ≤50] |
| **8. Self-description** — [detail](core/layers/README-l8.md) | Can it answer questions about *itself* — what it is holding, what it lost, how full it is — rather than only about what it was told? | coverage **514** [≥450] · F **711** [≥650] · groundedness **1000** and labelling **1000** [both =1000] · B **1000** | **0 of 74** questions [must be ≤10] |
| **9. Birth** — [detail](core/layers/README-l9.md) | From its own description of itself, can it emit a working simpler memory program — and does that child actually run and pass Level 1's whole test? | conformance **1000** (the child passes 24 of 24) · groundedness **1000** (48 of 48: each declared property both genuinely derived from the parent's state *and* actually exhibited by the child) · lineage **1000** · promoted-own-output **0/0/0** · B **1000** | **0 of 6** [must be ≤1] |

Two rows deserve a word, because their numbers look wrong until you know why.

* **Level 6 scores 955, not 1000, and that is the point.** Its test material
  contains 100 pairs of situations that are *identical* to any reader once the
  names are stripped, with a hidden coin deciding which one is true. Flip every
  coin and the material comes out byte-for-byte the same while the answer key
  changes — so no reader, however good, can be right about both halves of a pair.
  Every reader gets exactly 100 wrong. The whole capability being tested is that
  the program **says "50%" before it answers**, on exactly those questions, and
  it does: its calibration error is 0.
* **Level 9's gate is one clause wide, and the project says so first.** Four of
  its five requirements are met free by anything that emits a working program at
  all; only one — whether the child's declared properties are genuinely derived
  from the parent's own state *and* actually exhibited by the child — separates
  anything. The margin over the strongest fake is 375 permille, and the project
  publishes the bound rather than only the win.

---

## 3. Why these numbers are worth something

A benchmark grading its own reference program is the easiest thing in the world
to fake. Here is what stands against that, in the order it happened.

**The rulebook was written first, and then frozen.** The constitution —
[`BOUNDARY.md`](BOUNDARY.md) — was written before a line of the engine existed,
and has never been edited since. It has no amendment procedure at all. When a
session decides a rule in it is wrong, the required response is to write the
objection into the log and *stop*; a human decides. Nine levels of engine code
were built against a document that could not move to accommodate them.

**Every passing mark had to be proved fair before it counted.** After an early
mark turned out to be *unreachable by any program at all* on the material it was
bound to, the project adopted a standing rule: before a mark counts for anything,
someone must compute and write down the arithmetic showing it sits **strictly
below** what a perfect program could reach on that material and **strictly above**
what a program lacking the capability could reach by luck. The rule's own phrase
is *attainability precedes authority* — a mark without that arithmetic is "a
number in a table, not a test." The order is fixed and it is the whole safeguard:
**arithmetic, then tests, then engine**, so that no threshold and no choice of
material can be quietly tuned to what the program already happens to do. (These
human decisions are written into a frozen, append-only supplement and are called
**rulings**; there are eleven.)

**That rule then cost this project five of its own test sets.** Each was
disqualified by the arithmetic, with the cause recorded verbatim — including one
disqualified a single session after this project had frozen it, by a limit that
same session measured and published about itself. Two of the five were found by
sessions that computed the numbers, saw the material could not support the mark,
**withheld the engine and stopped** rather than shipping around the finding.

**One prediction was registered in advance, tested, and was wrong — and it is
published as wrong.** A session noticed that the way this project reads its own
session notes had, at three levels running, quietly removed the exact case each
of those levels was supposed to discriminate — and it staked a prediction, in
writing, on a level that had not been built yet: that Level 9 would do the same.
Level 9 was then built, and the prediction was tested on the same notes by a test
written so it could have gone either way. **It failed.** Six growing slices of the
project's own history were each asked to describe a successor; all six produced
one, all six descriptions differed from each other, and a program that ignored the
history entirely was bounded at 583 permille against a required 1000 — so the case
the prediction said would be missing was reached, on the project's own data.
The refutation is published with the same emphasis the three confirmations got,
in [`packaging/HONESTY.md §4`](packaging/HONESTY.md) and
[`packaging/CATALOG.md §2.4`](packaging/CATALOG.md), and the half of the
prediction that *was* true is priced rather than waved away: two of eight
declared fields are degenerate on this data, worth 12 of 48 cells to a do-nothing
program for free. **A test you cannot fail is not a test, and a prediction that
cannot be refuted is not a prediction.**

**The project ran itself on its own memory system, and its promise-keeping was
scored.** Every session wrote its own summary into a small store built on this
engine and read it back at the next session — using your own product on yourself
is commonly called **dogfooding**, and it is where a genuine engine defect
surfaced that every test then in the suite was blind to: it was found by *using*
the thing, not by measuring it, and it was fixed test-first, with the failing test
written before the fix and its accusing error message preserved.

That store can also be handed a promise: *when some future session asserts X, give
me back this note.* **Four such promises were made over the life of the project,
and all four were kept** — each fired exactly once,
at the session whose summary satisfied its condition, and the ledger closed at
four fired and none outstanding. That is the Level 5 capability, measured on the
project's own history instead of on material written for the purpose. The
uncomfortable detail is kept too: one of the four arrived *right about the session
and wrong about the order*, one stage later than it was useful, and that lateness
is recorded in the document it was supposed to improve rather than tidied away.

**The documentation is checked, not trusted.** Every number published in this
repository's public write-up is re-measured against the engine on every run
(`trials/ops/packaging/t_scorecard.py`), and every quotation in the findings
catalog is compared against the document it is quoted from
(`trials/ops/packaging/t_catalog.py`). A published figure that drifts from the
program is a **failing suite**, not a stale sentence. And nothing may be committed
here unless `python3 trials/run.py` exits 0 — documentation-only changes
included.

---

## 4. For technical readers

### Running it

```
python3 trials/run.py                  # the gate: the whole suite, exit 0 or nothing ships
python3 -m trials --engine ours        # the per-level scorecard
python3 -m trials --list-engines       # what else can be graded here
python3 -m trials --engine reference   # a foreign engine, put on the same rows
```

Zero third-party dependencies; Python 3 standard library only, and inside the
engine only from a frozen nine-module whitelist (`core/WHITELIST`). Within the
engine there is no file or network access, no environment read, no wall clock, no
floating-point arithmetic, and no randomness — the one xorshift generator in the
repository builds the corpora and the engine never imports it. Every corpus
regenerates byte-for-byte from its seed — a *corpus* being a fixed body of test
material — and determinism is enforced by a class of tests rather than hoped for.

**Current state: `766 trials — 764 green, 2 skipped by design, 0 red`, exit 0.**
Expect somewhere between five and fifteen minutes of wall time depending on the
machine, and nearly all of it goes on one deliberate trade: the reverse index that
would turn reconstruction into a lookup costs a third of a cell per stored fact —
343 permille against a 250 permille limit — so query time pays what storage
cannot.

The two skips are by design, documented as conditional arithmetic rather than as
gaps. One measurement in the record is explicitly **not** in the suite: the
Level-4 handicapped whole-stream run costs about 663 seconds, fifteen times the
whole suite, so it was measured once out of suite at reconstruction F 302, with
its reproduction command recorded; what runs every time is a prefix ladder
converging on it from below (292 → 297 → 300) plus a scale-invariance assertion.

The card prints tiers for Levels 1–7 only. Its gate table is keyed by test path,
and the Level-8 and Level-9 constants live in shared task modules instead — so
those two rows are **re-measured by the suite** against the same registry every
other gate is read from, rather than printed by the card. That is a fact about the
card, not about what is published.

### Testing your own memory system against it

The suite never talks to an engine directly. It talks to an **adapter**, and
`BOUNDARY.md §7` — copied verbatim to
[`trials/adapters/INTERFACE.md`](trials/adapters/INTERFACE.md) — defines the whole
surface: three pure functions (`ingest`, `query`, `snapshot`), an Answer object,
and `make_engine(layer_cap)` for the handicapped runs.

**What the repository actually does today**, stated plainly so nobody discovers it
the hard way:

* **A foreign engine really is graded on the same rows.**
  `trials/adapters/external/reference.py` is an engine written against the
  interface that imports nothing from `core/`. It clears Levels 1 and 2, fails
  Levels 3 and 4, and is deliberately **not measured above that** — a zero on a
  level an engine does not claim says nothing true about the engine and something
  misleading about the card. That is how the harness shows it is generic *and*
  discriminating.
* **The contract's implicit half is written down**, in
  [`trials/adapters/README.md`](trials/adapters/README.md), because `§7` is frozen
  and could not be patched: `occupancy`, `budget_cap` and `next_t` are read as
  **attributes**; `restore(bytes) -> state` sits beside `snapshot`; `last_cost`
  serves the budget measure; from Level 6 the `confidence` field must be an
  **integer permille**, refused at the read rather than scored low; from Level 7 a
  `generate` answer carries a `lineage` field that is absent or one of
  `{observed, generated}`.
* **No adapter here opens a socket, reads an environment variable, or wants a
  key**, and none will from inside an automated session. The adapters for **Mem0**
  and **Letta** carry their interface mappings in full and deliberately **stop
  short of the call** — they raise rather than abstain, precisely so a stub can
  never emit a number for a system that was never run.
* **Grading a live external system is a human-supervised step, not something this
  repository does to itself.** It needs a provider key, network egress, and a
  tolerance for a score that is a *sample* rather than a measurement. And the
  hardest part is not the plumbing: **none of the systems read for this project
  exposes capability capping at all**, so the handicapped half of every
  level is not expressible against them without an adapter inventing something —
  and every invention is the adapter's editorial choice, which belongs in the
  report beside the score rather than behind it.

Adding one: read `INTERFACE.md` and the implicit half, write the mapping down
first as the two stubs do, register it in `external/__init__.py::ADAPTERS`, and
grade it under a human with the non-determinism stated.

---

## 5. Honest limitations

**The biggest risk to this record, stated by the record itself and translated
here without softening: most of the harder levels are graded on test material
this project built for itself.** Twelve of the corpora here were generated by the
same project that wrote the engine, and several were frozen *specifically*
because an earlier one could not tell a capability from its absence. That is
defensible — material that cannot discriminate is useless for grading — and it is
also exactly the shape of a benchmark tuned to its own engine. A reader is
entitled to weigh it as such.

**The single mitigation is a corpus of real data, and it is half an answer.** It
is a frozen snapshot of this project's own session notes: 66 events, written by
one project about itself. Half of the original complaint has been answered — that
snapshot used to be 25 events cut five levels earlier, and it is no longer stale.
**The other half is not retired, and that is the honest part.** On those 66 real
events, Levels 5, 6 and 7 still cannot be graded at all — for three *different*
reasons, each of which grew sharper rather than weaker as the corpus nearly
tripled — and Levels 8 and 9 are not measured on it at all. Two and a half times
as much real data did not move a single level from "cannot grade" to a score.

**On that real data, a rival that cannot forget beats this engine, and it is in
the scorecard rather than a footnote.** The reference external engine simply fills
up and then refuses; it returns **27 of 66** real events exactly, against this
engine's **12**. That is not a bug in either — counting events rewards keeping the
cheapest, and this engine's inherited importance rule spends its budget on the
most recent, which here are also the largest — but whether "the latest few
sessions in full" or "the first many" is the better memory of a project is a
judgement nothing here makes. The same inversion has now been measured at three
sizes (11 vs 2, 22 vs 7, 27 vs 12) and has never once gone this project's way.

**The strongest check available has not happened.** Nothing here has been
peer-reviewed, replicated externally, or run against another live system.
Completing a nine-level ladder is not external validation of it. **The thing that
would settle this is somebody else's memory system running the same test** — which
is why the interface, the adapter contract, and what a competing system would have
to show on each axis are all written down.

**Four things this project has to disclose about its own engine rather than boast
about:**

* At Level 6 it ships an engine that is **wrong on purpose**, 100 times, by a
  theorem in the material rather than by defect (see §2 above). `F 955` may not be
  quoted beside the `F 1000` of the levels below without that theorem.
* At Level 7 it returns items **no event ever carried**. Its novelty score is a
  byte comparison against the store *at the moment of the run*; once the caller
  writes the output back, the store contains it. Measured over three rounds of
  exactly that, the byte-novel share falls **60 → 30 → 0** while the labelling
  holds at 1000. Quoting `novelty 1000` without naming the store it was measured
  against is a citation error this project's own rules forbid.
* At Level 8 the calibration requirement was **refused outright** rather than
  cleared — on the ground that at that level a non-empty wrong-answer class is a
  property of a bad engine and never of the material. The numbers are still
  computed and published beside the row, ungated. Reading them as a cleared
  requirement is reading a refusal as a pass.
* At Level 9, *"from the self-model alone"* is a restriction on the emitter's
  committed source code: **checkable, and not falsifiable by replay**. Every other
  requirement in this ladder can be broken by a run; that one cannot. Two things
  bound it and neither cancels it — the restriction is structural (the frozen
  import whitelist makes the engine unable to import a corpus or a test at all,
  and a test asserts by syntax tree that it names none of them), and the
  *exhibited* half of the requirement **is** falsifiable, which is what the
  disloyal-successor baseline at 625 measures.

**One open question is now open permanently.** A composed answer carries no
contradiction history, so the confidence model falls through to "certain" on it
and the calibration measure cannot see the difference. Closing it needs material
on which a composed answer can be *wrong*; Level 9 produced none, and there is no
tenth level to produce one. `ECE 0` at Levels 6, 7 and 8 is **not** evidence this
is closed.

**The ordering itself is a design commitment, not a finding.** That memory
capability is ladder-shaped — that consolidation presupposes forgetting, which
presupposes recall — is asserted by this project's constitution and is established
by nothing in it. An architecture that reached Level 5 without Level 3 would not
be caught by this benchmark; it would score 0 on Level 3 and be right to.

**And this is not a production memory library.** No server, no persistence beyond
one JSON snapshot, no concurrency, no API stability promise, and no embeddings or
learned ranking — ever, since the import whitelist is frozen and floats are
prohibited in the engine. A system with embeddings will beat it wherever paraphrase
matters. That is not the claim. The claim is a *floor*: what any system must at
minimum be able to do, exactly, before fuzzier grading is worth arguing about.

---

## 6. Read further

| document | what it is |
|---|---|
| [`BOUNDARY.md`](BOUNDARY.md) | **the constitution** — the frozen rulebook. Written before the engine, never edited, no amendment mechanism. Start at §5 for the nine levels. |
| [`BOUNDARY-RULINGS.md`](BOUNDARY-RULINGS.md) | **the case law** — eleven frozen, append-only decisions a human took when the constitution did not settle a question. Where the passing marks for the last two levels actually live. |
| [`packaging/README-public.md`](packaging/README-public.md) | the full public write-up: the positioning against prior work, the five disqualified test sets, the complete scorecard with every figure, and both real-data tiers. |
| [`packaging/CATALOG.md`](packaging/CATALOG.md) | **the findings** — the seven classic ways a memory fails with a test against every row, four failure modes of *benchmarks* this ladder minted, and the six-kind taxonomy of "cannot do this at all". |
| [`packaging/HONESTY.md`](packaging/HONESTY.md) | the claims discipline: what this is, what it is not, the engine defect found by dogfooding and fixed test-first, and how to cite every number here. Read it before quoting anything. |
| [`core/layers/README.md`](core/layers/README.md) | the nine level write-ups, one per level — each stating what its level *cannot* express as carefully as what it can. |
| [`autopsy/GAPMAP.md`](autopsy/GAPMAP.md) | the prior art: seven systems read from source, each pinned to the commit it was traced at, and the one thing all of them do — write down the information that would make them correct, then never read it where it counts. |
| [`BOUNDARY.log`](BOUNDARY.log) | every session ever run, append-only, 64 lines and about 712 KB. |
| [`LORE.md`](LORE.md) | the cultivation metaphor, quarantined to exactly one file so that no other document has to carry it. |
