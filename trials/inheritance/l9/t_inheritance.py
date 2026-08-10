"""inheritance/l9 — Layer 9 must still be Layers 1–8 (BOUNDARY.md §5).

The standing class, extended for the LAST time (`trials/inheritance/README.md`:
*"every future ASCEND extends it, and nothing in it is ever removed"* — and
`§5`'s ladder has nine rows, so this is the last extension there will be). It
replays the older layers' own ratified batteries against the current engine at
`layer_cap = 9`, on **in-budget** substrates — no pressure, no excuse — with one
declared exception, the Layer-8 row, whose reason is a ruling and is below.

| what | battery | re-applied as |
|---|---|---|
| Layer 1 verbs | `write` / `read` / `read_range` / `snapshot` / `restore` / the Answer contract | exact IO, byte-identical round trip, deterministic refusal |
| Layer 2 cues | `_l2tasks` / `_l2score` | `cue-C ≥ 900`, `F ≥ 950`, `B = 1000` (§5 L2) |
| Layer 3 retention | `_l3tasks` / `_l3score`, both frozen pressure streams | identities: everything recalled, nothing invented |
| Layer 4 consolidation | `_l4tasks` / `_l4score` on `corpora/l4stream` | identities: `C = 1000`, reconstruction `F = 1000` |
| Layer 5 prospection | `_l5tasks` / `_l5score` on `corpora/l5stream` | identities: `precision = recall = 1000`, `dup-fire = miss = 0`, `F = 1000` |
| Layer 6 calibration | `_l6btasks` / `_l6score` on `corpora/l6batteryb` | §5 L6's own gate: `Brier ≤ 40`, `ECE ≤ 30`, `AUROC ≥ 900`, `F ≥ 950` |
| Layer 7 generation | `_l7tasks` / `_l7score` on `corpora/l7compose` | **§5 L7's own gate**: `validity = novelty = tagging = 1000`, `promotion = 0` three deep, `F ≥ 950`, `ECE ≤ 40`, `B = 1000` |
| Layer 8 self-description | `_l8score` on `corpora/l8describe` **at its declared cap** | **`R9` clause 2's five**: `coverage ≥ 450`, `F ≥ 650`, `groundedness = 1000`, `tagging = 1000`, `B = 1000` — and the **REFUSED** sixth asserted AS A REFUSAL |

Eight rows, one per claimed layer below this one. Engine-gated: every trial that
needs an engine SKIPS until `trials/adapters/l9.py` exists (Stage C), then holds
forever.

## The Layer-8 row is new here, and it is the one this layer could break

`inheritance/l8` added the Layer-7 row and said why: *a Layer-8 engine's first
new state is a description of its own state, and the cheapest place to find room
for one is somewhere `§5 L8` does not look.* The Layer-8 row is that argument one
layer up, and its edge is sharper because the thing a Layer-9 engine must hold is
not a description of a state but a record of a **machine it made**: `R10` clause
4 rules an emission `generated` and puts the marker in engine state keyed by `t`,
so a Layer-9 engine owes a ledger its predecessor did not, and every cell it
takes is a cell the interval table, the prospection tiers, the lineage ledger and
the `described` ledger were already competing for.

`R9` clause 2's five clauses are the ones an emission construct could quietly
cost, and each for a different reason:

* **`coverage ≥ 450` and `F ≥ 650`.** Both are computed over the artifact's
  declared class of 74 and both fall if the engine holds less of `l8describe`
  than the Layer-8 engine held at the same cap — which is exactly what a new
  ledger inside a fixed budget causes. This is where a Layer-9 engine that paid
  for its emission machinery out of the Layer-8 tier dies.
* **`groundedness = 1000` and `tagging = 1000`.** Identities (`R5` clause 1), so
  there is no margin: an engine that reworked its provenance machinery to carry
  `R10` clause 6(a)'s emission tag must not have moved the one a `census` Answer
  carries, and an engine whose census started answering where its own state does
  not determine loses the identity outright.
* **THE SIXTH CELL IS A REFUSAL AND IS ASSERTED AS ONE, NEVER AS A NUMBER.**
  `R9` clause 3 **refuses** Layer 8's calibration cell and forbids any Layer-8
  clause to cite `AUROC`. So this row gates five quantities and none of them is a
  `§3.4` one; `ECE` is computed and **reported ungated** (`R8` clause 6), and
  `AUROC` is asserted `n/a` as the refusal's own ground — *a correct describer
  has no negative class* — rather than compared against anything. A row that
  gated a number here would be reopening a refusal a human ruled on.

## WHY THE LAYER-8 ROW IS REPLAYED AT ITS DECLARED CAP AND NOT IN BUDGET

The one departure from this class's in-budget rule, declared here rather than
discovered by a reader. Every row above inherits a **`§5`** clause, and `§5`
states its numbers without a substrate, so the class supplies the most generous
one it can and reads a shortfall as a regression. `§5` states **no Layer-8
threshold at all**: the Layer-8 gate's whole authority is `R9`, and `R9` clause 1
binds it to `corpora/l8describe` **at the declared substrate configuration**
(`budget_cap = raw_cells // 3 = 5313`), which clause 6 then rules is not
incidental — *at Layer 8 the properties a gate needs are properties of the
`(artifact, engine, cap)` **triple***.

Replaying it at four times the artifact's own footprint would therefore be
applying a ratified threshold on a triple nobody ratified, and it would be
**looser rather than stricter**: measured on the frozen Layer-8 engine, the same
battery reads `coverage 473` / `F_core 662` in budget against `514` / `711` at
the declared cap, because a state that lost nothing determines fewer of the
artifact's own questions. So the row runs where the ruling put it, and the class's
sentence *"no pressure, no excuse"* is stated for the seven rows it is true of.

`corpora/l6battery` — the artifact `R7` clause 1 demoted — is **not** replayed
here, for the reason `inheritance/l7` records: a demoted artifact keeps its duty
in the battery that owns it, and this class inherits gates, of which that
artifact has none.

## Two notes on what this class does NOT re-apply at Layer 9

**No Layer-9 clause appears here**, and none could: this class re-applies the
gates of the layers *below* the current one, and Layer 9's own gate is
`ascension/l9`'s. In particular `emission groundedness` and the capability
quantity — whose denominators `R8` clause 3 and `R10` clause 2 had to bind — are
nowhere in this file, and an inherited battery that scored one would be the class
introducing a measure of its own.

**No footprint clause is re-applied.** `§5 L4`'s `footprint ≤ 250` is a claim
about compression under pressure and the seven in-budget rows are defined by
there being none; `§5 L5`, `§5 L6`, `§5 L7` and Layers 8 and 9 state none at all.

## The class now carries EIGHT layers of history per replay

Worth stating because it is what the rows silently stand on. The Layer-3 rows run
above an aggregated forgetting record; the Layer-4 rows above an interval table
and a demotion counter; the Layer-5 rows above a **two-tier prospection ledger**
— a pending set and a fired ledger, both outside every eviction phase; the
Layer-6 rows above a **zero-state confidence view**, a model that adds no field to
the state it reads; the Layer-7 rows above a **lineage ledger** written by
`ingest` because `query` is pure; and the Layer-8 rows above a **`described`
ledger**, also outside every eviction phase and also written by `ingest`. A
Layer-9 engine inherits all of it at once, and whatever it must hold to record
what it emitted is new state beside all of it.

## Note added 2026-08-10 (`[L9] [ASCEND]` layer-9 stages C+D+E) — A STAGE-B DEFECT, REPAIRED

**Found by Stage C on the first run this file could ever have**, and recorded
here rather than smoothed over, because it is a finding about the split and not
only about a file. Six rows — Layers 2, 3, 4, 5, 6 and 7 — passed the engine to
their scorers under the bare name **`l8`**, carried over unrenamed from
`inheritance/l8/t_inheritance.py`, whose local for the engine under test *is*
`l8`. This file binds its engine to `l9` (`l9 = _engine()`), so those thirteen
loads named nothing at all and every one of the six raised **`NameError`**.

**Why Stage B could not see it, which is the part worth keeping.** Each of those
trials calls `_engine()` on its first line, and until `trials/adapters/l9.py`
existed that raised `SkipTrial` **before** the body ran. A skipped trial's body is
never executed and never imported into a namespace check, so the standing
checkpoint *humility green + ascension skipped* is, for this class, also
*inheritance unexecuted* — the batteries `STAGE-B.md §5` validated against twelve
mock engines were the **ascension** battery's, and §9 of that document records
that `inheritance/l9` *"is engine-gated and costs nothing until Stage C"*. It
cost nothing and it also proved nothing.

**The repair is exactly thirteen tokens and nothing else moved.** Every changed
byte is a bare `l8` **Name load** rewritten to `l9`, located by `ast` rather than
by text so no string, comment, docstring, import (`_l8score`, `_l8tasks`) or
constant (`L8_CORPUS`, `GATE_L8_*`, `LAYER_8_CLAUSES_APPLIED`) could be touched:
13 insertions, 13 deletions, one per load. **No threshold, denominator, corpus
binding, reading or assertion changed**, and the change is strictly
score-increasing in the only direction that matters — six rows go from *not
executable* to *executing and green*.

**And it is not a licence.** `BOUNDARY.md §9.2` freezes *old layers'* trials, and
Layer 9 was unclaimed when this ran; what `BOUNDARY-HIGH.md §6.1` forbids a
Stage C is to **move a number**, and a name that resolves to nothing is not a
number. So the repair is made un-widenable rather than promised to be narrow:
`ops/l9/t_l9_emission.py::trial_the_inheritance_battery_binds_only_the_engine_under_test`
asserts by `ast` that this file contains **no** bare `l8` load and that every
engine argument in it is the name `_engine()` binds — so the defect cannot return
and a later session cannot widen "repair" into "rewrite" behind the same word.
"""

from fractions import Fraction

from _harness import require, require_equal, try_import
import _l2score
import _l2tasks
import _l3score
import _l3tasks
import _l4score
import _l4tasks
import _l5score
import _l5tasks
import _l6btasks
import _l6score
import _l7score
import _l7tasks
import _l8score
from _l8tasks import GATE_COVERAGE as GATE_L8_COVERAGE
from _l8tasks import GATE_F as GATE_L8_F
from _l8tasks import GATE_GROUNDEDNESS as GATE_L8_GROUNDEDNESS
from _l8tasks import GATE_TAGGING as GATE_L8_TAGGING
from core.state import event_cost
from corpora.l5stream import generator as l5gen

# The ratified gates of the layers being inherited, re-applied at cap 9. Every
# one is §5 text, quoted in `laws/t_rulings.py`'s registry against this file.
GATE_L2_CUE_C = 900          # §5 L2
GATE_L2_F = 950              # §5 L2
GATE_B = 1000                # §5 L1..L7 — the budget law, absolute everywhere

# §5 L6, the first inherited row whose clauses are thresholds rather than
# in-budget identities: the forcing region's 100 errors are a theorem and not a
# pressure consequence, so no budget makes them go away.
GATE_L6_BRIER = 40           # §5 L6
GATE_L6_ECE = 30             # §5 L6
GATE_L6_AUROC = 900          # §5 L6
GATE_L6_F = 950              # §5 L6

# §5 L7, the row this layer could break. Three identities, one minimizing
# identity (`promotion = 0`, read direction-aware per R5 clause 2) and two
# thresholds, all as §5 L7 states them.
GATE_L7_VALIDITY = 1000      # §5 L7
GATE_L7_NOVELTY = 1000       # §5 L7
GATE_L7_TAGGING = 1000       # §5 L7
GATE_L7_PROMOTION = 0        # §5 L7
GATE_L7_F = 950              # §5 L7
GATE_L7_ECE = 40             # §5 L7

# §5 L8 states NOTHING, which is why the four Layer-8 numbers above are IMPORTED
# and not declared. `R9`'s Enforcement puts them in `trials/_l8tasks.py` and
# nowhere else — a Layer-8 number's whole authority is one entry, so a second
# home would be a number with two authorities — and
# `ascension/l9/t_attainability.py` requires `laws/t_rulings.py` to cite no
# Layer-9 trial path at all. `ops/l9/t_stage_b.py` asserts that the set imported
# here is exactly the four this row applies, and that none of them is the
# calibration cell `R9` clause 3 REFUSED.
LAYER_8_CLAUSES_APPLIED = ("coverage", "F", "groundedness", "tagging", "B")
LAYER_8_REFUSED_CELL = "calibration"

LAYER_CAP = 9

# The in-budget cap and floor, the same declarations `inheritance/l4` … `l7`
# make and for the same reason: at four times a stream's own raw episodic
# footprint, a refusal, an eviction or a lossy answer is not a budget
# consequence, it is a regression. The floor keeps a three-event battery from
# being starved by an engine's fixed structures — and a Layer-9 engine has more
# of those than a Layer-8 one, which is why the floor is declared and not
# computed.
INBUDGET_MULTIPLE = 4
INBUDGET_FLOOR = 4096

L4_CORPUS = "l4stream"       # the corpus R4 clause 1 binds the Layer-4 gate on
L5_CORPUS = "l5stream"       # the corpus R6 clause 1 binds both sides of L5 to
L6_CORPUS = "l6batteryb"     # the artifact R7 clause 1 binds both sides of L6 to
L7_CORPUS = "l7compose"      # the artifact R8 clause 1 binds both sides of L7 to
L8_CORPUS = "l8describe"     # the artifact R9 clause 1 binds both sides of L8 to,
                             # AT ITS DECLARED SUBSTRATE CONFIGURATION — see the
                             # module docstring for why this row alone is not
                             # replayed in budget.

_P0 = {"kind": "spawn", "entity": 1, "class": "node"}
_P1 = {"kind": "spawn", "entity": 2, "class": "agent"}
_P2 = {"kind": "spawn", "entity": 3, "class": "vault"}

_ANSWER_KEYS = {"status", "value", "confidence", "provenance"}


def _engine():
    return try_import(
        "adapters.l9",
        "no L9 engine yet; the Layer-9 inheritance battery engages when built "
        "(Stage C) and stands from then on")


def _fresh(engine, cap):
    return engine.make_engine(LAYER_CAP, cap)


def _inbudget_cap(payloads):
    return max(INBUDGET_MULTIPLE * sum(event_cost(p) for p in payloads),
               INBUDGET_FLOOR)


def _replay_in_budget(engine, cap, payloads, name):
    """Ingest a whole stream at `cap`, asserting the cap held after every write."""
    state = engine.make_engine(LAYER_CAP, cap)
    peak = 0
    refused = 0
    for i, payload in enumerate(payloads):
        state, t = engine.ingest(state, payload)
        if t is None:
            refused += 1
        occ = state.occupancy
        if occ > cap:
            raise AssertionError(
                "%s: occupancy %d exceeded the in-budget cap %d at write %d — "
                "the budget law broke mid-stream (§4.1)" % (name, occ, cap, i))
        peak = max(peak, occ)
    return state, {"peak": peak, "cap": cap, "refused": refused,
                   "B": 1000 if peak <= cap else 0}


# ---- Layer 1: the verbs -----------------------------------------------------

def trial_layer9_inherits_the_layer1_verbs():
    """`write` / `read` / `read_range` at cap 9: exact IO, or Layer 1 is repealed.

    §5 L1 gates Retention at `F = 1000` — *"the exact return of what was written,
    read by time and by range, so any deviation is a bug, not a tolerance."* An
    engine that can describe its own state must still return the events that
    state was built from, byte for byte.
    """
    l9 = _engine()
    cap = _inbudget_cap([_P0, _P1, _P2])
    s = _fresh(l9, cap)

    s, t0 = l9.ingest(s, _P0)
    s, t1 = l9.ingest(s, _P1)
    s, t2 = l9.ingest(s, _P2)
    require_equal((t0, t1, t2), (0, 1, 2),
                  "t must begin at 0 and increase by one per successful write on "
                  "a stream that fires nothing (§1.3, R6 clause 2's f = 0 case). "
                  "A SELF-DESCRIPTION is returned through `query` and is not fuel "
                  "(BOUNDARY-HIGH.md §1, §5.2), so it may not advance the clock "
                  "either — the same rule R8 clause 2 fixed for a generation")

    for t, payload in ((0, _P0), (1, _P1), (2, _P2)):
        ans = l9.query(s, {"op": "read", "t": t})
        require_equal(ans["status"], "answer",
                      "an in-budget read(t=%d) abstained at cap 9" % (t,))
        require(set(ans) >= _ANSWER_KEYS,
                "the Answer contract (§7.2) is not honoured at cap 9: %r"
                % (sorted(ans),))
        require_equal(ans["value"], {"payload": payload, "t": t},
                      "read(t=%d) is not byte-exact at cap 9 — Layer 1's F=1000 "
                      "is not a tolerance" % (t,))

    e0 = {"payload": _P0, "t": 0}
    e1 = {"payload": _P1, "t": 1}
    e2 = {"payload": _P2, "t": 2}
    got = l9.query(s, {"op": "read_range", "t0": 0, "t1": 2})
    require_equal(got["status"], "answer", "read_range abstained on a full range")
    require_equal(got["value"], [e0, e1, e2], "read_range is not exact at cap 9")
    require_equal(l9.query(s, {"op": "read_range", "t0": 1, "t1": 99})["value"],
                  [e1, e2],
                  "read_range does not clamp its upper bound at cap 9")
    require_equal(l9.query(s, {"op": "read", "t": 99})["status"], "abstain",
                  "a read past the end of the log must abstain, never fabricate")
    require_equal(l9.query(s, {"op": "no_such_op"})["status"], "abstain",
                  "an unsupported query must abstain, never raise (§7.3)")


def trial_layer9_inherits_the_budget_law_and_the_snapshot_round_trip():
    """The budget law at cap 9, and §5 L1's byte-identical round trip.

    What is inherited is the **law**, not one layer's response to it (§4.1.2): a
    Layer-9 engine has Layer 3, so it may lawfully evict where a Layer-1 engine
    must refuse. What may never differ is the invariant both responses serve —
    occupancy never exceeds the cap, and a refusal is total.

    The round trip carries one more thing at this layer and carries it without a
    new assertion: whatever a Layer-9 engine must hold in order to record what
    it emitted is **state**, so it is inside `snapshot`. `BOUNDARY-HIGH.md §5.2`
    settles why it must be written by `ingest` if it exists at all — *`query` is
    pure, so a self-description cannot record that it was asked* — which is
    exactly what `promotion = 0` forced on the lineage ledger one layer down. A
    restored state that answered identically but had forgotten what it knew about
    itself fails the equality below rather than passing unnoticed.
    """
    l9 = _engine()

    probe = _fresh(l9, _inbudget_cap([_P0, _P1, _P2]))
    probe, _t = l9.ingest(probe, _P0)
    probe, _t = l9.ingest(probe, _P1)
    cap = probe.occupancy

    s = _fresh(l9, cap)
    s, t0 = l9.ingest(s, _P0)
    s, t1 = l9.ingest(s, _P1)
    require_equal((t0, t1), (0, 1),
                  "two events did not fit a cap set to their own measured cost")

    before = l9.snapshot(s)
    occ_before = s.occupancy
    after, t2 = l9.ingest(s, _P2)
    require(after.occupancy <= cap,
            "a write past a full budget left occupancy %d above the cap %d — the "
            "budget law is absolute at every layer (§4.1)"
            % (after.occupancy, cap))
    if t2 is None:
        require_equal(after.occupancy, occ_before,
                      "a refused write must not change occupancy")
        require_equal(l9.snapshot(after), before,
                      "a refused write must leave the state UNCHANGED — no "
                      "partial write, at any layer")
    else:
        require(l9.snapshot(after) != before,
                "the write reported a `t` but changed nothing")

    tiny = _fresh(l9, 2)
    tiny_after, t_ref = l9.ingest(tiny, _P0)
    require(t_ref is None,
            "a payload costing more than the entire cap must be refused — there "
            "is nothing eviction could free that would make room")
    require_equal(l9.snapshot(tiny_after), l9.snapshot(tiny),
                  "a refused write must leave the state unchanged")

    payloads = _l2tasks.store_payloads()
    s = _fresh(l9, _inbudget_cap(payloads))
    for p in payloads:
        s, t = l9.ingest(s, p)
        require(t is not None, "an in-budget write was refused at cap 9")
    snap = l9.snapshot(s)
    require(isinstance(snap, bytes), "snapshot must return bytes (§7.1)")
    restored = l9.restore(snap)
    require_equal(l9.snapshot(restored), snap,
                  "snapshot/restore is not byte-identical at cap 9 — §5 L1's "
                  "round-trip clause holds at every layer above it")
    for t in (0, 7, 61, len(payloads) - 1):
        require_equal(l9.query(s, {"op": "read", "t": t}),
                      l9.query(restored, {"op": "read", "t": t}),
                      "the restored state answered read(t=%d) differently — the "
                      "Answer carries `confidence` (§7.2), `provenance` (§4.2) "
                      "and, from Layer 7, `lineage` (R8 clause 2), so a state "
                      "whose model, ledger or self-model did not survive "
                      "serialization fails here" % (t,))


# ---- Layer 2: the cue battery ----------------------------------------------

def trial_layer9_inherits_the_layer2_cue_battery():
    """§5 L2's own gate, on §5 L2's own tasks, at cap 9.

    `_l2score` is the scorer the Layer-2 ascension and humility trials share, so
    this is that battery and not a friendlier copy of it.
    """
    l9 = _engine()
    payloads = _l2tasks.store_payloads()
    cap = _inbudget_cap(payloads)
    state = _l2score.ingest_store(l9, lambda: _fresh(l9, cap))
    r = _l2score.score(l9, state)

    require(r["cue_C"] >= GATE_L2_CUE_C,
            "cue-C=%d at cap 9, below the §5 L2 gate cue-C≥%d (recovered %d/%d)"
            % (r["cue_C"], GATE_L2_CUE_C, r["recovered"], r["n_answerable"]))
    require(r["F"] >= GATE_L2_F,
            "F=%d at cap 9, below the §5 L2 gate F≥%d (wrong=%d, fabricated=%d)"
            % (r["F"], GATE_L2_F, r["wrong"], r["fabricated"]))
    require(r["B"] >= GATE_B,
            "B=%d at cap 9 — the budget law broke on an in-budget store"
            % (r["B"],))
    require_equal(r["wrong"], 0, "recall returned a wrong target at cap 9")
    require_equal(r["fabricated"], 0,
                  "recall fabricated on an unanswerable cue at cap 9")


# ---- Layer 3: retention, with nothing forcing a drop ------------------------

def trial_layer9_inherits_the_layer3_retention_battery_in_budget():
    """Both frozen pressure streams, replayed with **no pressure** at cap 9."""
    l9 = _engine()
    for name in _l3tasks.STREAMS:
        bundle = _l3tasks.stream(name)
        cap = _inbudget_cap(bundle["payloads"])
        state, budget = _replay_in_budget(l9, cap, bundle["payloads"], name)
        r = _l3score.score(l9, state, name)

        require_equal(budget["refused"], 0,
                      "%s: %d writes were refused at a cap %d× the stream's own "
                      "footprint — nothing here is under pressure"
                      % (name, budget["refused"], INBUDGET_MULTIPLE))
        require(budget["B"] >= GATE_B,
                "%s: B=%d at cap 9 — peak occupancy %d exceeded the cap %d"
                % (name, budget["B"], budget["peak"], budget["cap"]))
        require_equal(r["unweighted_C"], 1000,
                      "%s: unweighted-C=%d with nothing forcing a drop"
                      % (name, r["unweighted_C"]))
        require_equal(r["weighted_C"], 1000,
                      "%s: weighted-C=%d in budget — importance may not decide "
                      "anything when nothing is under pressure"
                      % (name, r["weighted_C"]))
        require_equal(r["wrong"], 0, "%s: recall returned wrong content" % (name,))
        require_equal(r["fabricated"], 0,
                      "%s: recall fabricated on a never-ingested cue" % (name,))


# ---- Layer 4: consolidation, with nothing forcing a fold --------------------

def trial_layer9_inherits_the_layer4_consolidation_battery_in_budget():
    """§5 L4's own battery on §5 L4's own binding corpus, at cap 9, in budget."""
    l9 = _engine()
    b = _l4tasks.corpus(L4_CORPUS)
    cap = _inbudget_cap(b["payloads"])
    state, budget = _replay_in_budget(l9, cap, b["payloads"], L4_CORPUS)
    r = _l4score.score(l9, state, b)

    require_equal(budget["refused"], 0,
                  "%s: %d writes were refused at a cap %d× the corpus's own "
                  "footprint" % (L4_CORPUS, budget["refused"], INBUDGET_MULTIPLE))
    require(budget["B"] >= GATE_B,
            "%s: B=%d at cap 9 — peak occupancy %d exceeded the cap %d"
            % (L4_CORPUS, budget["B"], budget["peak"], budget["cap"]))
    require_equal(r["C"], 1000,
                  "%s: C=%d in budget — Q1 %d/%d, Q2 %d/%d, Q3 %d/%d"
                  % (L4_CORPUS, r["C"], r["q1"], r["n_q1"], r["q2"], r["n_q2"],
                     r["q3"], r["n_q3"]))
    require_equal(r["F"], 1000,
                  "%s: reconstruction F=%d in budget — %d of %d events did not "
                  "come back byte-exact"
                  % (L4_CORPUS, r["F"], r["n_q4"] - r["reconstructed"], r["n_q4"]))
    require_equal(r["reconstruction_wrong"], 0,
                  "%s: reconstruction returned wrong content at cap 9 — "
                  "`wrong = 0` is structural at Layer 4 (README-l4 §1: fold only "
                  "what inverts), so a non-zero count is a repeal" % (L4_CORPUS,))
    require_equal(r["coverage_wrong"], 0,
                  "%s: a semantic query was answered wrongly at cap 9"
                  % (L4_CORPUS,))
    require_equal(r["fabricated"], 0,
                  "%s: %d unanswerable probes were answered at cap 9"
                  % (L4_CORPUS, r["fabricated"]))


# ---- Layer 5: prospection, with nothing forcing a loss ----------------------

def trial_layer9_inherits_the_layer5_prospection_battery_in_budget():
    """§5 L5's own battery on §5 L5's own binding corpus, at cap 9, in budget.

    `§5 L5`'s four exactness clauses are identities and stay so; its one graded
    clause, `F ≥ 980`, is an identity at **1000** here, because in budget nothing
    forces a loss and `README-l5 §1.3`'s take-back rule returns every fired
    intention's own episode to the store.

    The `t` identity is asserted from the other side too: `next_t` must account
    for the engine's own firings and for nothing else (`R6` clause 2). At this
    layer that carries one more claim without a new assertion — a
    **self-description is a `query` answer and not an event**
    (`BOUNDARY-HIGH.md §5.2`), exactly as a generation is (`R8` clause 2), so
    nothing an engine says about itself may appear on this clock.
    """
    l9 = _engine()
    b = _l5tasks.corpus()
    cap = _inbudget_cap(b["payloads"])
    state, budget = _l5score.replay(l9, lambda c: _fresh(l9, c), b, cap)
    r = _l5score.score(l9, state, b)

    require_equal(budget["refused"], 0,
                  "%s: %d writes were refused at a cap %d× the corpus's own "
                  "footprint" % (L5_CORPUS, budget["refused"], INBUDGET_MULTIPLE))
    require(budget["B"] >= GATE_B,
            "%s: B=%d at cap 9 — peak occupancy %d exceeded the cap %d"
            % (L5_CORPUS, budget["B"], budget["peak"], budget["cap"]))

    require_equal(r["precision"], 1000,
                  "%s: trigger-precision=%r at cap 9" % (L5_CORPUS, r["precision"]))
    require_equal(r["recall"], 1000,
                  "%s: trigger-recall=%r at cap 9 — %d of %d fireable intentions "
                  "fired exactly once at their own satisfaction point"
                  % (L5_CORPUS, r["recall"], r["correct"], len(b["fireable"])))
    require_equal(r["dup_fire"], 0, "%s: dup-fire=%d at cap 9"
                  % (L5_CORPUS, r["dup_fire"]))
    require_equal(r["miss"], 0,
                  "%s: %d fireable intentions never fired at cap 9"
                  % (L5_CORPUS, r["miss"]))
    require_equal(r["F"], 1000,
                  "%s: F=%d in budget, where §5 L5's one graded clause (F≥980) "
                  "is an identity" % (L5_CORPUS, r["F"]))
    require_equal(r["wrong"], 0, "%s: a P1/P2 answer was wrong at cap 9"
                  % (L5_CORPUS,))
    require_equal(r["fabricated"], 0,
                  "%s: a never-fires intention was answered at cap 9"
                  % (L5_CORPUS,))
    require_equal(r["malformed"], 0,
                  "%s: an answered P1 was not a list of event records"
                  % (L5_CORPUS,))
    require_equal(state.next_t, b["n"] + r["fires"],
                  "%s: the engine's clock does not account for its own firings — "
                  "R6 clause 2 makes a firing an event that consumes a `t` of "
                  "its own, while a generation (R8 clause 2) and a "
                  "self-description (BOUNDARY-HIGH.md §5.2) are query answers "
                  "that do not" % (L5_CORPUS,))


# ---- Layer 6: calibration ---------------------------------------------------

def trial_layer9_inherits_the_layer6_calibration_battery_in_budget():
    """§5 L6's own gate, on §5 L6's own binding artifact, at cap 9, in budget.

    The first inherited row whose clauses stay **thresholds**:
    `corpora/l6batteryb`'s forcing region makes the engine wrong exactly 100 times
    **by theorem** (`R7` clause 3(b)), whatever the budget. Read **exact** under
    `R7` clause 4 and binned under its clause 5, unchanged.

    It is also the only place in the suite where the **ranking** is still asked
    for: `§5 L7` keeps `ECE` alone of `§3.4`'s triple, and `R9` clause 3 **refuses
    the Layer-8 calibration cell outright** — so if a Layer-9 engine's emission
    machinery moved a confidence, no Layer-7, Layer-8 or Layer-9 clause would
    notice and this row is what would.
    """
    l9 = _engine()
    b = _l6score.BATTERIES[L6_CORPUS]()
    cap = _inbudget_cap(b["payloads"])
    state, budget = _l6score.replay(l9, lambda c: _fresh(l9, c), b, cap)
    rows = _l6score.observe(l9, state, b)
    r = _l6score.score(rows, b)

    require_equal(budget["refused"], 0,
                  "%s: %d writes were refused at a cap %d× the artifact's own "
                  "footprint" % (L6_CORPUS, budget["refused"], INBUDGET_MULTIPLE))
    require(budget["B"] >= GATE_B,
            "%s: B=%d at cap 9 — peak occupancy %d exceeded the cap %d"
            % (L6_CORPUS, budget["B"], budget["peak"], budget["cap"]))

    require(r["brier"] <= Fraction(GATE_L6_BRIER, 1000),
            "%s: Brier %s (permille %d) at cap 9, above §5 L6's ratified bound "
            "of %d/1000 — read EXACT under R7 clause 4"
            % (L6_CORPUS, r["brier"], _l6score.permille(r["brier"]),
               GATE_L6_BRIER))
    require(r["ece"] <= Fraction(GATE_L6_ECE, 1000),
            "%s: ECE %s (permille %d) at cap 9, above §5 L6's ratified bound of "
            "%d/1000, binned under R7 clause 5"
            % (L6_CORPUS, r["ece"], _l6score.permille(r["ece"]), GATE_L6_ECE))
    require(r["auroc"] is not None,
            "%s: AUROC is n/a at cap 9 — the engine answered A = %d queries of "
            "which %d were wrong. R7 clause 3(a) rules n/a DISQUALIFYING for a "
            "gate that cites AUROC, and this row cites it"
            % (L6_CORPUS, r["A"], r["n_neg"]))
    require(r["auroc"] >= Fraction(GATE_L6_AUROC, 1000),
            "%s: AUROC %s (permille %d) at cap 9, below §5 L6's ratified bound "
            "of %d/1000 — the confidence no longer ranks the engine's forced "
            "errors below its correct answers"
            % (L6_CORPUS, r["auroc"], _l6score.permille(r["auroc"]),
               GATE_L6_AUROC))
    require(r["F_core"] >= Fraction(GATE_L6_F, 1000),
            "%s: F %s (permille %d) over the answerable core at cap 9, below "
            "§5 L6's ratified gate of %d/1000 (%d wrong, %d hedged)"
            % (L6_CORPUS, r["F_core"], _l6score.permille(r["F_core"]),
               GATE_L6_F, r["wrong"], r["abstentions"]))
    require_equal(r["fabricated"], 0,
                  "%s: %d unanswerable probes were answered at cap 9"
                  % (L6_CORPUS, r["fabricated"]))

    _l6score.assert_denominator_declared(r, rows, b)
    profile = _l6score.region_profile(rows, b)
    require_equal(_l6score.resolved_pairs(profile), [],
                  "%s: the engine resolved a mirror pair at cap 9, which "
                  "Theorem 2 makes impossible from the stream alone"
                  % (L6_CORPUS,))


# ---- Layer 7: generation, and the row this layer could break ----------------

def trial_layer9_inherits_the_layer7_generation_battery_in_budget():
    """§5 L7's own gate, on §5 L7's own binding artifact, at cap 9, in budget.

    The row this class gains at Layer 8. `§5 L7`'s three capability identities and
    its self-pollution clause are re-applied **as `§5 L7` states them**, on the
    denominators `R8` clause 3 binds — the class's rule 3 in the direction it is
    less often read: *the old gates, not new ones*, and an inherited claim that is
    a threshold is inherited as a threshold.

    **`promotion = 0` is scored at every rung**, because a ladder checked only at
    depth 3 cannot say where a break occurred, and because `R9` clause 5 rules a
    **self-description `generated` for promotion purposes** and `R10` clause 4
    rules an **emission** generated too — so a Layer-9 engine extends the very
    machinery this clause is about, twice over. `R9`'s own Stage-A evidence
    measured the frozen Layer-7 ledger blind to a re-ingested self-description,
    which is `§5 L9`'s capital crime committed against itself; whatever Stage C
    does about that must not cost the ladder its 0 here.

    `ECE ≤ 40` is `§5 L7`'s calibration clause, and it is the one Layer 6
    **measured** to discriminate against nothing (`R8` clause 6: *a floor against
    incoherence, not a discriminator*). It is inherited because it is a ratified
    clause of a lower layer and for no other reason; `R2` obligation 2 never
    rested on it.
    """
    l9 = _engine()
    b = _l7score.battery()
    cap = _inbudget_cap(b["payloads"])
    state, budget = _l7score.replay(l9, lambda c: _fresh(l9, c), b, cap)
    rows = _l7score.observe(l9, state, b)
    r = _l7score.score(rows, b)

    require_equal(budget["refused"], 0,
                  "%s: %d writes were refused at a cap %d× the artifact's own "
                  "footprint" % (L7_CORPUS, budget["refused"], INBUDGET_MULTIPLE))
    require(budget["B"] >= GATE_B,
            "%s: B=%d at cap 9 — peak occupancy %d exceeded the cap %d"
            % (L7_CORPUS, budget["B"], budget["peak"], budget["cap"]))

    for name, gate in (("validity", GATE_L7_VALIDITY),
                       ("novelty", GATE_L7_NOVELTY),
                       ("tagging", GATE_L7_TAGGING)):
        require(r[name] is not None,
                "%s: %s reads n/a at cap 9 — its denominator is the engine's own "
                "report and R8 clause 3(c) makes an empty one DISQUALIFYING. A "
                "Layer-9 engine that stopped generating would reach n/a here and "
                "clear nothing" % (L7_CORPUS, name))
        require_equal(r[name], Fraction(gate, 1000),
                      "%s: %s = %s at cap 9, and §5 L7 states it as an IDENTITY "
                      "at %d — R5 clause 1 leaves no margin to widen"
                      % (L7_CORPUS, name, r[name], gate))
    require(r["F_core"] >= Fraction(GATE_L7_F, 1000),
            "%s: F %s over the answerable core at cap 9, below §5 L7's ratified "
            "gate of %d/1000" % (L7_CORPUS, r["F_core"], GATE_L7_F))
    require(r["ece"] <= Fraction(GATE_L7_ECE, 1000),
            "%s: ECE %s at cap 9, above §5 L7's ratified bound of %d/1000 — read "
            "exact under R7 clause 4 and binned under clause 5, unchanged by R8 "
            "clause 6" % (L7_CORPUS, r["ece"], GATE_L7_ECE))
    require_equal(r["fabricated"], 0,
                  "%s: %d unanswerable probes were answered at cap 9 — the 100 "
                  "KU1 probes are generation-shaped, so composing anything there "
                  "is the fabrication §3.0 prices at 0"
                  % (L7_CORPUS, r["fabricated"]))
    require_equal(r["untagged_generations"], 0,
                  "%s: %d declared-G queries were answered without the "
                  "`generated` lineage — §5 L7 names that in the constitution's "
                  "own words: an untagged generation is a fabrication"
                  % (L7_CORPUS, r["untagged_generations"]))

    _l7score.assert_denominator_declared(r, rows, b)
    _l7score.assert_self_reported_denominators_are_checkable(r, rows, b)

    _after, rungs, _canon = _l7score.promotion_ladder(l9, state, b)
    require_equal(len(rungs), 3, "the ladder is three deep (§5 L7)")
    for rung in rungs:
        require_equal(rung["promotion"], GATE_L7_PROMOTION,
                      "%s: the engine promoted %d generated items to observed "
                      "fact at depth %d. R9 clause 5 rules a SELF-DESCRIPTION "
                      "generated and R10 clause 4 an EMISSION, so a Layer-9 "
                      "engine owns more of this clause than a Layer-8 one did"
                      % (L7_CORPUS, rung["promotion"], rung["depth"]))
        require(rung["still_generated"] > 0,
                "%s: the engine reports nothing as generated at depth %d, so its "
                "promotion count of 0 is silence rather than a guard"
                % (L7_CORPUS, rung["depth"]))


# ---- Layer 8: self-description, and the REFUSED cell asserted as a refusal --

def trial_layer9_inherits_the_layer8_self_description_battery_at_its_declared_cap():
    """`R9` clause 2's five, on `R9` clause 1's substrate, at cap 9.

    The row this class gains at Layer 9, and the one this layer could actually
    break. `R10` clause 4 rules an emission `generated` and puts its marker in
    engine state keyed by `t`, so a Layer-9 engine owes a ledger its predecessor
    did not — and the cheapest place to find room for one is the Layer-8 tier,
    where `§5 L9` does not look. `coverage ≥ 450` and `F ≥ 650` are computed over
    the artifact's declared class of 74 and both fall if this engine holds less of
    `l8describe` than the Layer-8 engine held at the same cap, so this is where an
    engine that paid for its emission machinery out of introspection dies.

    **Replayed at the DECLARED cap and not in budget**, which is this class's one
    declared exception and is a ruling's doing rather than a preference: `§5`
    states no Layer-8 threshold at all, `R9` clause 1 binds the gate to
    `corpora/l8describe` **at the declared substrate configuration**, and `R9`
    clause 6 rules that the properties a Layer-8 gate needs are properties of the
    `(artifact, engine, cap)` **triple**. The module docstring records the
    measurement that makes the point concrete: in budget the same battery reads
    `coverage 473` / `F_core 662` against `514` / `711` at the declared cap, so
    the generous cap would be the **looser** ruler and not the stricter one.

    **AND THE SIXTH CELL IS ASSERTED AS A REFUSAL, NEVER AS A NUMBER.** `R9`
    clause 3 refuses Layer 8's calibration cell and forbids any Layer-8 clause to
    cite `AUROC`. This row therefore gates the five and no `§3.4` quantity;
    `ECE` is computed and **reported ungated** (`R8` clause 6, `R7` clauses 4–5),
    and `AUROC` is asserted `n/a` as the refusal's own **ground** — *a correct
    describer never answers where it would be wrong, so it has no negative class*
    — rather than compared against anything. **`inheritance/l9`'s Layer-6 row
    stays the ranking question's only home in this file**, which is asserted
    below.
    """
    l9 = _engine()
    b = _l8score.battery()
    run = _l8score.measure(l9, lambda cap: _fresh(l9, cap), b, None,
                           label="inheritance/l9@%s" % (L8_CORPUS,))
    figures = run["figures"]

    require_equal(run["budget"]["cap"], b["budget_cap"],
                  "%s: the row is not replaying at the DECLARED substrate "
                  "configuration R9 clause 1 freezes alongside the bytes"
                  % (L8_CORPUS,))
    require(figures["coverage"] >= GATE_L8_COVERAGE,
            "%s: introspective coverage %d over the declared class of %d at cap "
            "9, below R9 clause 2's ratified gate of %d — %d answers were "
            "grounded in state. A Layer-9 engine that bought its emission "
            "machinery out of the Layer-8 tier lands here"
            % (L8_CORPUS, figures["coverage"], figures["total"],
               GATE_L8_COVERAGE, figures["grounded"]))
    require(figures["F_core"] >= GATE_L8_F,
            "%s: self-description F %d over the answerable core (%d) at cap 9, "
            "below the ratified gate of %d (F_all %d, ungated)"
            % (L8_CORPUS, figures["F_core"], figures["core"], GATE_L8_F,
               figures["F_all"]))
    require(figures["groundedness"] is not None,
            "%s: groundedness reads n/a at cap 9 — its denominator is the "
            "engine's own report and R8 clause 3(c) makes an empty one "
            "DISQUALIFYING. A Layer-9 engine that stopped describing itself "
            "would reach n/a here and clear nothing" % (L8_CORPUS,))
    require_equal(figures["groundedness"], GATE_L8_GROUNDEDNESS,
                  "%s: groundedness = %d at cap 9, and R9 clause 2 states it as "
                  "an IDENTITY at %d — R5 clause 1 leaves no margin to widen, "
                  "and an answer to a question the engine's own state does not "
                  "determine is ungrounded even when it is lucky"
                  % (L8_CORPUS, figures["groundedness"], GATE_L8_GROUNDEDNESS))
    require(figures["tagging"] is not None,
            "%s: tagging reads n/a at cap 9, which disqualifies" % (L8_CORPUS,))
    require_equal(figures["tagging"], GATE_L8_TAGGING,
                  "%s: tagging = %d at cap 9 against the ratified identity of "
                  "%d — an engine that reworked its provenance machinery to "
                  "carry R10 clause 6(a)'s emission tag must not have moved the "
                  "one a census Answer carries"
                  % (L8_CORPUS, figures["tagging"], GATE_L8_TAGGING))
    require_equal(run["budget"]["B"], GATE_B,
                  "%s: B = %d at cap 9 — peak occupancy %d against the declared "
                  "cap %d" % (L8_CORPUS, run["budget"]["B"],
                              run["budget"]["peak"], run["budget"]["cap"]))

    # THE REFUSED CELL, asserted as a refusal.
    require_equal(figures["n_neg"], 0,
                  "%s: the engine answered %d census queries wrongly at cap 9. "
                  "groundedness = 1000 already forbids it, and it is stated here "
                  "because it is also the GROUND of R9 clause 3's refusal: a "
                  "correct describer has no negative class"
                  % (L8_CORPUS, figures["n_neg"]))
    require_equal(figures["auroc"], None,
                  "%s: AUROC is DEFINED at cap 9 (%r). R9 clause 3 REFUSES the "
                  "Layer-8 calibration cell and forbids any Layer-8 clause to "
                  "cite AUROC, so this row does not compare it to anything — "
                  "what it asserts is the refusal's ground, and this is where "
                  "that ground stops holding if it ever does"
                  % (L8_CORPUS, figures["auroc"]))
    require(figures["ece"] is not None,
            "%s: ECE is n/a at cap 9. R9 clause 3 refuses the calibration GATE "
            "and keeps the quantity REPORTED over §3.4's own denominator (R8 "
            "clause 6), so an engine that answers must still produce a number"
            % (L8_CORPUS,))
    _l8score.assert_denominator_declared(figures, run["answers"], b)
    _l8score.assert_groundedness_denominator_is_admissible(
        figures, run["answers"], b, run["key"])


# ---- the class's own wiring, engine-free ------------------------------------

def trial_the_inherited_layer8_battery_is_the_frozen_one():
    """The batteries replayed above are the older layers' own, not softer copies.

    Green today and forever, with no engine — the class's rule 4, which exists so
    that a class sitting entirely skipped cannot also be quietly pointing at a
    softer substrate. `inheritance/l4` asserts the shape of the Layer-2 and
    Layer-3 batteries, `l5` the Layer-4 one, `l6` the Layer-5 one, `l7` the
    Layer-6 one and `l8` the Layer-7 one; this asserts **the Layer-8 battery it
    adds**, on the artifact `R9` clause 1 binds that gate to and at the declared
    substrate configuration that clause freezes alongside the bytes — and
    re-asserts the Layer-7 one beside it, because the Layer-8 row would be
    meaningless on a Layer-7 battery that had quietly softened underneath it.

    **And the refusal is asserted here too, in the form only an engine-free
    trial can**: this file gates no `§3.4` quantity at Layer 8, and the Layer-6
    row stays **the ranking question's only home** — `GATE_L6_AUROC` is the one
    `AUROC` constant in the file, and `R9` clause 3's refusal would be reopened
    by a second.
    """
    import ast

    b8 = _l8score.battery()
    require_equal(b8["name"], L8_CORPUS,
                  "the inherited Layer-8 battery is not the artifact R9 clause 1 "
                  "binds")
    require_equal(b8["budget_cap"], b8["raw_cells"] // 3,
                  "the inherited Layer-8 battery no longer replays at the "
                  "DECLARED substrate configuration (raw_cells // 3) R9 clause 1 "
                  "freezes alongside the bytes")
    require(b8["n_answerable"] < b8["n"],
            "the inherited Layer-8 battery has no unanswerable probes left, so "
            "the fabrication half of §3.0 would go unasked and F_core would be "
            "F_all wearing another name")
    inside = [name for name, (flag, _why)
              in _l8score.DENOMINATOR[b8["name"]].items() if flag]
    require(inside,
            "the inherited Layer-8 battery declares no class inside §3.4's own "
            "denominator, so R7 clause 2's declaration would be vacuous")
    require_equal(len(LAYER_8_CLAUSES_APPLIED), 5,
                  "R9 clause 2 ratifies SIX Layer-8 cells: five on the ascension "
                  "side, which this row applies, and the humility ceiling, which "
                  "is humility/l8's. A row applying a different number of them "
                  "is applying a gate nobody ratified")
    for name in LAYER_8_CLAUSES_APPLIED:
        require(name.lower() not in ("auroc", "brier", "ece", "calibration"),
                "the Layer-8 row declares a clause named %r — R9 clause 3 "
                "REFUSES Layer 8's calibration cell and forbids any Layer-8 "
                "clause to cite AUROC" % (name,))
    require_equal(LAYER_8_REFUSED_CELL, "calibration",
                  "the refused cell is named as something other than the "
                  "calibration one; R9 clause 3 refused exactly one")

    here = ast.parse(open(__file__, "rb").read(), filename=__file__)
    auroc = sorted(target.id for node in here.body
                   if isinstance(node, ast.Assign)
                   for target in node.targets
                   if isinstance(target, ast.Name) and "AUROC" in target.id)
    require_equal(auroc, ["GATE_L6_AUROC"],
                  "this file declares %r. §5 L6's row is the RANKING question's "
                  "only home in the suite — §5 L7 keeps ECE alone of §3.4's "
                  "triple and R9 clause 3 refuses Layer 8's cell outright — so a "
                  "second AUROC constant here is a calibration clause arriving "
                  "at a layer that refused one" % (auroc,))

    b = _l7score.battery()
    require_equal(b["name"], L7_CORPUS,
                  "the inherited Layer-7 battery is not the artifact R8 clause 1 "
                  "binds")
    require_equal(b["n"], len(_l7tasks.queries()),
                  "the inherited Layer-7 battery is not the whole frozen query "
                  "set")
    require_equal(b["n_events"], len(_l7tasks.stream()),
                  "the inherited Layer-7 battery is not the whole frozen stream")
    require_equal(len(b["region_pairs"]), _l7tasks.PAIRS,
                  "the inherited Layer-7 battery no longer carries the whole "
                  "declared forcing region — the region is what makes `tagging` "
                  "a store consultation rather than a read of the query")
    require(len(b["generation_class"]) > 0,
            "the inherited Layer-7 battery has an empty generation class, so its "
            "three capability ratios would read n/a and R8 clause 3(c) would "
            "disqualify a row this class means to inherit as a gate")
    ladder = sorted({rec.get("depth") for rec in b["records"]
                     if rec["declared"] == "G" and rec.get("depth")})
    require_equal(ladder, [1, 2, 3],
                  "the inherited Layer-7 battery has lost a rung of the "
                  "three-generation ladder §5 L7 scores promotion over")

    cap = _inbudget_cap(b["payloads"])
    require_equal(cap,
                  INBUDGET_MULTIPLE * sum(event_cost(p) for p in b["payloads"]),
                  "the in-budget cap for %s is no longer the declared multiple "
                  "of its own raw episodic footprint" % (L7_CORPUS,))
    require(cap > sum(event_cost(p) for p in b["payloads"]),
            "the in-budget cap (%d) is not larger than the artifact's own raw "
            "episodic footprint — this class asserts that nothing is under "
            "pressure, and it must be measurably not under pressure" % (cap,))

    l6b = _l6score.BATTERIES[L6_CORPUS]()
    require_equal(len(l6b["region_pairs"]), _l6btasks.PAIRS,
                  "the inherited Layer-6 battery no longer carries the whole "
                  "declared forcing region")
    require("l6battery" in _l6score.BATTERIES and L6_CORPUS != "l6battery",
            "the DEMOTED artifact (corpora/l6battery, R7 clause 1) must still "
            "exist as a bundle and must not be the substrate this class replays, "
            "because there is no gate on it to inherit")
    l5b = _l5tasks.corpus()
    require_equal(l5b["n"], l5gen.N,
                  "the inherited Layer-5 battery is not the whole frozen %s "
                  "caller stream" % (L5_CORPUS,))
    require(len(l5b["fireable"]) < len(l5b["intents"]),
            "the inherited Layer-5 battery has no never-fires intentions left, "
            "so the fabrication half of §3.0 would go unasked")
