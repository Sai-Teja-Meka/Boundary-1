# CLOSE-OUT.md — the final `PULSE`'s survey, and the checklist the last moves inherit

> **Dated note, 2026-08-11 (`[L9] [PACKAGE]`) — DISCHARGED. Every box in §3 is
> ticked and not one of them is ticked here.** The checklist below stands exactly
> as the final `PULSE` wrote it, unticked, because it is a record of what was
> *owed* and a document that edited itself into a record of what was *done* would
> be worth nothing to a reader auditing the difference.
>
> **Where each item landed** is published in `packaging/CATALOG.md §4.6`, which
> carries §2's routing table with a third column and, unlike this file, has a
> trial behind it. The short version: `R11` (2026-08-10) took the two items §2
> routed to a ruling; `[L9] [PACKAGE]` (2026-08-11) took the other three and every
> obligation in §3, including the one §3 could only make conditional — the `v2`
> freeze, cut under `R11` clause 6 at **66 events, 935 397 bytes**, with the scrub
> re-run as a gate.
>
> **§4's recommendation was taken and its dependency was real.** The order held —
> `R11` then `PACKAGE`, not inverted — and `R11` drafted and appended in one
> session on the `R1`–`R3` precedent this survey recommended, with the human's
> review at its own PR. Neither of the two ways out was cheaper than the other by
> accident: the second would have cost an extra session, and there was none left.

`[L9] [PULSE]`, 2026-08-10. **This document binds nothing.** It declares no gate
constant, publishes no scorecard row, freezes no corpus, moves no threshold,
edits nothing frozen, and rules on nothing at all. It is a survey **reported as
findings**, in the shape the post-L4, post-L5, post-L6, post-L7 and post-L8
`PULSE`s used, and it is deposited here rather than in `trials/` for the same
reason the post-L8 `PULSE` deposited `trials/ascension/l9/PRE-READ.md` into the
next arc's directory: **the next move's session should find it where that move
lives.**

It is deliberately **not** listed in `packaging/README.md`'s deliverable index. A
`PACKAGE` deliverable is a published artifact with a docs-are-checked trial
behind it; this is a handoff note from the move that is not allowed to write one.

`§5`'s ladder has nine rows, all nine are claimed, and
`BOUNDARY-HIGH.md §6.1`'s schedule ends with the Layer-9 arc. So this is the last
survey of its kind, and the four sections below are what it found.

---

## §1. Catalog extensions, stated for the `PACKAGE` to freeze

`packaging/CATALOG.md §2` publishes **three** extensions — the denominator law,
the novelty horizon, the lateness theorem. The survey states **four** for the
final `PACKAGE` to freeze, and the fourth arrives with something none of the
three had: a **measured boundary**.

### 1.1 THE NARROWING PATTERN, *with its boundary condition*

**Proposed at the post-L8 `PULSE`** (`BOUNDARY.log` line 56) as an INSTRUMENT
finding beside the novelty horizon, not a fourth Schacter sin — both are failures
of an **instrument** where all seven sins are failures of an **engine**. The
project's own dogfood reading had removed the discriminating case of three
consecutive layers, each for a different reason, each individually correct, each
a property of the READING and not of the layer:

| instance | layer | the narrowing | recorded |
|---|---|---|---|
| 1 | **L6** Meta-memory | no key of this reading is set-once, so the declared set-once set is EMPTY and `permille(1/d)` has nothing to price | `FIELD.md` 2026-08-02 |
| 2 | **L7** Generation | the reading's vocabulary and `COMPOSITION_FORM`'s are DISJOINT, so `generate` abstains everywhere and validity/novelty/tagging read `n/a` on empty denominators | `FIELD.md` 2026-08-03 |
| 3 | **L8** Self-description | the reading emits no weight field, so the recovered alphabet is `(1)`, `x = count` is uniquely solvable, and the forcing region is UNREACHABLE | `FIELD.md` 2026-08-09 |
| 4 | **L9** Birth | **predicted, tested, REFUTED** | `FIELD.md` 2026-08-10 |

**The fourth instance was staked in advance and scored.** The post-L8 `PULSE`
wrote *"IT PREDICTS ITS OWN FOURTH INSTANCE — at Layer 9 the same shape reads
`the reading cannot emit`"*. The final `DOGFOOD` asked the store in the layer's
own terms and the prediction **failed**: on six cumulative prefixes of this store
every fuel EMITS, the six derived specifications are pairwise distinct and
distinct on `R10`'s declared varying core, and a fuel-independent emitter is
bounded at **28 of 48 cells = 583‰** strictly below a gate of 1000.

**THE BOUNDARY CONDITION, which is what makes this worth cataloguing rather than
noting.** The three confirmed instances and the one refutation separate cleanly,
and the line between them is stateable:

> The narrowing removes a layer's discriminating case when the case needs
> **DIVERSITY WITHIN A SINGLE STATE** — two values on one set-once key, a second
> vocabulary the reading does not emit, a third member in a weight alphabet. It
> does **not** remove the case when the case needs **DISTINCTNESS ACROSS STATES
> GROWN FROM DIFFERENT AMOUNTS OF FUEL** — which is what `R10` clause 1's
> pairwise-distinctness theorem asks for, and which a monotone narrowing cannot
> touch, because narrowing the reading narrows every prefix equally and leaves
> the prefixes different from each other.

L6, L7 and L8 each ask a question **inside** one state; L9 asks a question
**between** six. That is the whole difference, and it was not visible until a
layer of the second kind arrived.

**The half of the prediction that is true is priced and not conceded.** Two of
the eight declared specification fields are degenerate on this store — `weights`
is the `[L8]` singleton alphabet verbatim and `entities` is 1 because the store
holds one project — worth **12 of the 48 cells to a constant emitter for free**.
So the pattern is **present in the arithmetic and absent from the verdict**: it
shrinks the daylight and does not remove the case.

**And the census is a measurement rather than a sentence**: at `--budget 12000`
and `3000` the bound moves to 750‰ (four fields degenerate) and the verdict does
not move, because `reach` and `mean_cost_pm` still separate all six.

**What a `PACKAGE` should freeze**: the pattern, the four instances, the boundary
condition above, and the fact that it was published as a **pre-registered
prediction and scored REFUTED**. Each instance is already machine-checked layer
by layer as a CAUSE (`ops/dogfood/t_calibration.py`, `t_generation.py`,
`t_self_description.py`, `t_birth.py`), so the catalog adds the pattern and the
scored prediction, not a new check.

### 1.2 THE BORROWED INSTRUMENT — a sixth species of gate clause

`R10` clause 3 rules it, and it belongs in the catalog because it is the first
species whose hazard is neither emptiness nor self-report:

> A gate clause whose denominator is **another layer's frozen instrument** rather
> than a class of items. Its hazard is **APPLICABILITY** — an instrument frozen
> against one subject may not accept another — and its only lawful discharge is a
> **third artifact**: a generic scorer asserted to agree with the frozen one,
> **the frozen one right if they disagree**.

The two obvious discharges are forbidden — editing the frozen trial (`§9.2`) and
re-implementing it (the welding defect `autopsy/memoryagentbench` convicted MAB
of at defect #11) — and the third artifact, `trials/_l1score.py`, was built at
`[L4] [PACKAGE]` for reasons that had nothing to do with Layer 9. **A species
with no discharge is a refusal wearing a species's clothes**, which is why `R10`
clause 3 rules the discharge in the same clause.

### 1.3 THE RESERVED SUPPLY CLASS, beside blocked-as-a-class

Two vocabulary findings from the dogfood surface, and they are **different
facts** that a single word would merge:

* **BLOCKED — as a CLASS and not an op.** Reading (B) serves five of the six
  untagged diagnostics `R9` clause 4 named; `count` cannot be served, and the
  blocker is a class: **reading (B) serves exactly the diagnostics whose fold is
  over `t`-KEYED state**, and `§4.1`'s budget is precisely what turns `t`-keyed
  evidence into a summary. `lineage` is served here only because its ledger is
  empty; a store that composed would meet the same wall keyed by entity instead
  of by kind. Three things would unblock it and the shell rules none.
* **RESERVED — the third supply class, new at `[L9] [DOGFOOD]`.** `{"op":"birth"}`
  could be tagged and deliberately is not, because `R10` clause 6(a) takes
  reading (B) *on an EMISSION and for nothing else*. Before this the census had
  two answers, SUPPLIED and BLOCKED, and `birth` fell through to BLOCKED — which
  would have counted a **restraint** as a **wall** and broken the census's own
  claim that every blocked answer is a `count`.

> **`may not` and `cannot` are different facts about a surface**, and a reader who
> cannot tell them apart cannot tell a shell that ran out of warrant from a shell
> that ran out of nerve.

The tally the surface now prints: *8 answers the shell can tag over 5 ops; 7 it
cannot, over `count`; and 1 over `birth` it could and does not.*

### 1.4 THE SIX-KIND IMPOSSIBILITY TAXONOMY — pointer, and the count is final

`packaging/CATALOG.md §3` is titled *"The four-kind impossibility taxonomy —
FINAL"* and carries a section headed *"why the taxonomy stops at four"*. It is
**six**, and the two dated notes at the end of that section already record both
advances (`[L7] [ASCEND]` naming ABSENT SELF-REFERENCE, `[L8] [ASCEND]` naming
ABSENT INSTANTIATION), each saying in its own text that *the full rewrite is a
`PACKAGE` move's*.

| | layer | kind | named by |
|---|---|---|---|
| 1 | **L4** | ABSENT BITS | `humility/l4/IMPOSSIBILITY.md §3` |
| 2 | **L5** | ABSENT MACHINERY | `humility/l5/IMPOSSIBILITY.md §4` |
| 3 | **L6** | ABSENT ORDER | `humility/l6/IMPOSSIBILITY.md §4` |
| 4 | **L7** | ABSENT GENERATIVITY | `humility/l7/IMPOSSIBILITY.md §3` |
| 5 | **L8** | ABSENT SELF-REFERENCE | `humility/l8/IMPOSSIBILITY.md §3` |
| 6 | **L9** | ABSENT INSTANTIATION | `humility/l9/IMPOSSIBILITY.md §3` |

**The count is final in a sense no earlier count could claim**: `BOUNDARY-HIGH.md
§4.2` makes the naming a rule — *a kind is named at its layer's own Stage B, from
measurement, by the document that measures it* — and Layer 9's was the last Stage
B there will be. There are **eight** `IMPOSSIBILITY.md` files (`l2`–`l9`) against
six named kinds, and the standing paragraph about `l2` and `l3` (they predate the
naming and are not re-labelled) still stands and should survive the rewrite.

---

## §2. The five ruling-shaped items from the final `DOGFOOD`, ROUTED

`[L9] [DOGFOOD]`'s own commit says it: *"What is ruling-shaped is recorded for
R11 or the final PACKAGE and ruled nowhere here."* Here they are, with the
routing and one sentence of reasoning each. **This section routes; it does not
rule.**

| # | item | route | why |
|---|---|---|---|
| 1 | **RESERVED, the third supply class** — the shell declines to tag `{"op":"birth"}` although it could | **PACKAGE** | Nothing is contested: `R10` clause 6(a) already fixes the reading's scope, so what is owed is publication of a distinction the surface makes, not authority to make it. |
| 2 | **`count` BLOCKED as a class**, with its three named unblockings | **R11** | Two of the three unblockings touch a **frozen** artifact — identifying a counter's answer with `absent` reads a frozen `§4.2.3` bearer, and a predicate-shaped warrant is a schema form `§9.2` forbids — so no session may choose among them and a human must. |
| 3 | **`R10` clause 5 arriving in the child** — the successor's codec carries no `reminder`, exactly the four kinds `read(t)` still returns byte-exact | **PACKAGE** | The clause already rules the case and the divergence is already asserted as a SET EQUALITY in both directions; what remains is that a public document should not describe a successor as loyal without saying which kinds it is blind to. |
| 4 | **THE NARROWING PATTERN with its measured boundary** (§1.1 above) | **PACKAGE** | It is a catalog entry and the catalog is a `PACKAGE` deliverable; nothing about it needs authority, and its prediction has already been scored by a trial rather than by a ruling. |
| 5 | **`corpora/real-sessions/v2`, still STOPPED**, and its two blockers | **R11** | Both blockers are decisions a session is expressly forbidden to take — one authorizes an **irreversible** freeze, the other chooses between pinning a frozen fixture and superseding a frozen assertion — which is the definition of a human's call. |

### 2.1 `v2`'s two blockers, restated in `R11` shape

Stated as clauses a ruling could take, and **not drafted as ruling text**: no
session has ever written a ruling's normative sentences for it, and this one will
not start.

**BLOCKER ONE — the scrub finding, and the shorten-to-8 shape.**
`corpora/real-sessions/V2-FREEZE-STOPPED.md §2` records the stop: one scrub hit,
family `long_hex`, and the match is **`v1`'s own recorded corpus checksum**
sitting in the `[L4] [PACKAGE]` session summary at store `t = 25`. It is *a true
positive of the pattern and a false positive of the purpose* — this repository's
own published number, printed in `v1/MANIFEST.json`, `v1/README.md`,
`packaging/README-public.md` and `BOUNDARY.log`.

The shape a ruling would take is **the store's own habit, made the rule**: the
same decision names three checksums and **shortens two of them** — `be595ec1` (8
chars) and `595851e` (7) — and writes the third in full, so *the corpus does not
carry a habit; it carries one line where a habit lapsed.* An `R11` clause of that
shape would (a) declare the **shorten-to-8** convention for a checksum written
into a session summary, forward-binding on `remember`, and (b) rule what happens
to the one historical lapse — which is the part only a human may settle, because
each of the three available answers is refused to a session by the record itself:
freezing over a live finding is the one irreversible move on the list; dropping
or redacting the event would stop the corpus being a snapshot of the store, the
property `trial_the_corpus_is_fuel_by_construction_not_by_conversion` exists to
hold; and narrowing `long_hex` is **relaxing an instrument to admit a finding**,
against this repository's standing rule of *fix or withdraw, never relax*.

**BLOCKER TWO — `LATEST` to pinned-`v1`.** `trials/_l7tasks.py::_substrate_rows`
is Stage-A code **frozen at `[L6] [RULING]`** that reads the REAL corpus through a
late-bound `LATEST`. Freeze a `v2` and two things happen at once: the row keeps
the label `real-sessions/v1` while carrying `v2`'s payloads, and
`trial_no_frozen_artifact_carries_a_generation_required_query`'s
`require_equal(total, 85954)` becomes `85954 − 25 + |v2|` and the suite goes red.

**The finding it would go red on is not the finding it is measuring**: the same
instrument reads `absent = 0` on the live store, so a `v2` falls squarely inside
`R8` clause 1's refused class and forces no composition. What would move is the
**population**, not the **property** — the fifth substrate kill is unshaken.

The `R11` shape is a choice between exactly two: **pin the Stage-A fixture to
`v1`** — a one-token change that preserves the frozen measurement precisely,
leaving `85954` describing the same 25 events it always described — **or** rule
that the survey is meant to grow with the stock and **supersede the frozen
assertion** by ruling. `[L7] [PACKAGE]` deliberately did neither, *because both
are decisions about a frozen artifact*, and `trials/ops/packaging/t_real_sessions_v2.py`
asserts the arithmetic of the seam on every suite run so the figure a decision is
taken against cannot go stale in the meantime.

**Recommended, as a recommendation**: pin to `v1`. A reader of Layer 7 must be
able to find, *from Layer 7*, whether that fixture's number is about `v1` or
about whatever is latest — and pinning makes the frozen assertion go on meaning
exactly what it meant when it was frozen, which is the weaker and more honest of
the two. `R6` clause 1's principle points the same way: the seam is Layer 7's
business and not Layer 9's.

---

## §3. The final `PACKAGE`'s obligations — a checklist

Everything below is already owed by something on the record. Nothing here is new
work this survey invented.

- [ ] **`R10` clause 7's *"permanently"* condition is MET, and must be SAID.**
      `README-l7 §4`'s **ECE fall-through residual** stays open. `BOUNDARY-HIGH.md
      §2.2` closes it only on an artifact where a composed answer can be WRONG,
      and `R10` clause 7 requires a final `PACKAGE` to say it stays open
      **permanently** if Layer 9 produces no such artifact. **Layer 9 produced
      none** — `n_neg 0` throughout and no forced region in the emission class — so the condition is met and the sentence is now
      owed in the `PACKAGE`'s own text. `[L9] [ASCEND]` records the same
      (`BOUNDARY.log` line 60): *"README-l7 §4's ECE RESIDUAL STAYS OPEN and R10
      clause 7's 'permanently' condition is met by this artifact … which A FINAL
      PACKAGE MUST SAY."*
- [ ] **The stale `packaging/README-public.md` sentences, inventoried.** Four,
      all stale in the same direction, each now carrying a dated note and none
      rewritten (`R6` clause 3):
      1. front matter — *"**Seven of the nine** are built and certified"* → **nine**;
      2. front matter — *"the last two — self-description and birth — receive laws
         but **no thresholds at all**"* → both carry ratified gates (`R9`, `R10`);
      3. the appendix paragraph — *"**Two layers are unbuilt and have NO
         thresholds at all**"* → none are unbuilt;
      4. the `[L8] [PULSE]` note's — *"**`L9` is unchanged and still has no
         thresholds at all**"* → `R10` ratified all five cells with none refused.
      The rewrite that makes these read correctly **in their own text** is the
      `PACKAGE`'s; the notes are a `PULSE`'s stopgap and say so.
- [ ] **The `L8` and `L9` scorecard tiers.** The scorecard is **`L1`–`L7`** and
      its `L8`/`L9` rows read `unspecified`. Eleven ratified cells now exist
      (`R9`'s six of seven with the calibration cell REFUSED; `R10`'s five with
      none refused) and every one of them lives in `BOUNDARY-RULINGS.md` and
      `trials/laws/t_rulings.py`'s registry, where `trials/ops/packaging/t_scorecard.py`
      can check a published row against it. **`BOUNDARY-HIGH.md` still declares no
      number**, and publishing must not change that.
- [ ] **`packaging/CATALOG.md §3`, rewritten to six.** §1.4 above. The section
      heading, the *"why the taxonomy stops at four"* argument, the four-row
      table and `t_catalog.py`'s four-way quotation match all move together; the
      `l2`/`l3` paragraph does not.
- [ ] **`packaging/CATALOG.md §2`, extended to four.** §1.1 above — the narrowing
      pattern with its measured boundary, published as a scored prediction.
- [ ] **The narrowing verdict, published as a REFUTATION.** Not as a caveat: the
      pattern was proposed by one session, staked on a named future layer by the
      same session, and killed by a later session's measurement on the same
      store. `HONESTY.md` is where a project says what its own instruments cannot
      grade; this is the one place it can also say what it predicted, tested and
      got wrong.
- [ ] **Added by this survey:** the borrowed instrument (§1.2), the RESERVED
      supply class and `count`-blocked-as-a-class (§1.3), the successor's codec
      blindness (§2 item 3), and the routing table itself.
- [ ] **Conditional on `R11`:** cut `corpora/real-sessions/v2` under the
      authority `R11` gives, or record that it stays stopped. **Not before.**

---

## §4. Phase 4's close — **R11 then PACKAGE, CONFIRMED**, with one dependency named

The order stands. The survey looked for a dependency that would invert it and did
not find one — but it found one that changes **how `R11` is executed**, and it is
recorded here rather than discovered by that session.

**Why the order is not inverted.** The natural worry is that `R11` rules on a
corpus that does not exist, which is exactly the argument the post-L8 `PULSE` used
to keep the `v2` blockers out of the Layer-9 arc (*"a Layer-9 ruling written
before the final DOGFOOD would be ruling on a corpus that has not been cut yet"*).
It does not apply here. **Neither blocker is about `v2`'s bytes**: blocker one is
about a finding in the **committed store** and about an instrument, and blocker
two is about a **frozen Layer-7 fixture's late binding**. Both are decidable
today, and the freeze is what `R11` would **authorize** rather than what it would
describe. The reverse order is worse and irreversibly so: a `PACKAGE` that cut
`v2` first would be freezing over a live scrub finding, which
`V2-FREEZE-STOPPED.md` names as *the one irreversible move on this list*.

**THE DEPENDENCY: `R11` has no draft on disk.** Every entry since `R4` was
appended from a `RULING-R<N>-DRAFT.md` deposited by an **earlier** session and
reviewed by the human at **that** session's PR — the two-step
`BOUNDARY-HIGH.md §6.1` schedules for a Layer's arc. There is no Layer-11 arc and
no Stage A to deposit one, so `R11` would be the first entry in seven arriving
without a draft the human has already seen. Two ways out, and this survey
recommends the first:

1. **`R11` drafts and appends in one session, with the human's review at the
   `R11` PR itself.** This is not a new procedure — it is the `R1`–`R3`
   precedent (`BOUNDARY.log` line 16), which was never withdrawn and which the
   two-step grew out of rather than replaced. It costs no extra session, and the
   human's review still happens before anything merges, which is the property the
   two-step exists to protect.
2. **A `PACKAGE` deposits `RULING-R11-DRAFT.md`, measures `v2`, and freezes
   nothing; `R11` then appends; a second `PACKAGE` cuts `v2` and publishes.** It
   preserves the two-step exactly and costs **one extra session**, which the
   post-L8 `PULSE` already named as the counter-argument's own cost (*"every
   session left is scarce"*).

**Either way the ladder closes on a human's append and not on a session's
convenience**, which is the property worth protecting and the one both options
have.

---

## §5. Where this document is checked

**Nowhere, and that is deliberate.** It asserts no figure a trial does not
already assert somewhere else, so a trial over this file would be a trial over a
restatement. Every number in it is sourced in the same line: the census figures
to `shell/dogfood/FIELD.md` and `ops/dogfood/t_birth.py`, the `v2` arithmetic to
`trials/ops/packaging/t_real_sessions_v2.py`, the taxonomy to the eight
`IMPOSSIBILITY.md` files and `t_catalog.py`, the ratified cells to
`trials/laws/t_rulings.py`'s registry, and the ladder's gate figures to
`BOUNDARY.log` lines 12, 13, 17, 23, 32, 40, 46, 54 and 60.

What a `PACKAGE` publishes from here **does** get a trial, because
`packaging/` is checked and not trusted. That is the difference between this file
and the ones beside it.
