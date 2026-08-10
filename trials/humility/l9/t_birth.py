"""humility/l9 — Layer 9 (Birth) humility (BOUNDARY.md §6; R10 clause 2).

The ladder's last humility trial. It runs Layer 9's **own** battery —
`_l9score` over `corpora/l9birth` at the artifact's declared fuel population and
declared substrate configuration, the same instrument and the same artifact
`ascension/l9/t_birth.py` will be scored by — against the capped engine
`make_engine(layer_cap = 8)`, the Self-description engine, through the same
generic interface (`§7`). The ratified ceiling is `R10` clause 2's:

```
capped (conforming ∧ grounded ∧ tagged) ≤ 1 of 6
```

and the measurement is **0 of 6**, by arithmetic and not by margin. The
structural argument is `IMPOSSIBILITY.md`, and it is the **sixth kind** in the
ladder — the last the taxonomy will ever need, because `§5`'s table ends at row 9.

**GREEN this session, and that is the point of the split.** Pre-Layer-9,
`make_engine(8)` *is* the whole engine, so a capped run at 0 is the very fact the
gate needs Layer 9 for. The primary check runs against `adapters/l8` (present
since Layer 8 was claimed); an engine-gated confirmation against the Layer-9
engine *built and then capped to 8* skips until Stage C and then holds forever —
the shape `humility/l4`, `l5`, `l6`, `l7` and `l8` all use.

## The ceiling's measure is `BOUNDARY-HIGH.md §4.1`'s, and it is NEVER `F`

`§5`'s Layer-9 row states the ceiling as *specified at Phase 3→4 gate*, so unlike
Layers 1–7 the ceiling's **measure** was not stated even once and the Phase 3→4
gate document had to define it:

> **A Layer-8 or Layer-9 humility ceiling is stated over a capability quantity
> whose numerator counts correct self-descriptions (or correct emissions), and
> never over `F`.** An abstention contributes **nothing** to such a numerator.

`ATTAINABILITY.md §6.3` records that nothing in Layer 9's arithmetic is
`F`-shaped at all, so the ceiling could not have been stated over `F` even if
`§4.1` had allowed it: the capability quantity counts emissions that are
simultaneously **conforming**, **grounded** and **tagged**, over the artifact's
declared class of six, and an abstention contributes nothing to it.

## The `1` is READ, not left unread

`R8` clause 7's obligation, carried forward by `R9` clause 2 and not dropped
here: **1 of 6** means *"fewer than two simultaneously conforming, grounded and
tagged emissions"* — a real quantity, against a witness that reaches **6** and a
capped engine that reaches **0 by arithmetic**: `§7.1` fixes three operations and
Layer 9 adds none (`BOUNDARY-HIGH.md §5.2`, ratified for the fifth time by the
same argument), so a capped engine meets Layer 9's own task with a `query` it
does not support and `§7.3` makes that a **scored abstention**. `R10`'s Rationale
records why the number is not `0`: *a ceiling that a policy cannot fall below
measures nothing*, and `1` is the smallest number that leaves room for the
partially capable engine `§7.4` does not produce. The headroom is **five**.

## Where the constants are, and why not here

`§5` states **no** Layer-9 threshold at all — its row is a deferral where every
other row is a gate — so `R10`'s Enforcement puts all six ratified numbers in
`trials/_l9tasks.py` **and nowhere else**, and `CEILING_CAPABILITY` is imported
here. That is not tidiness:
`ascension/l9/t_attainability.py::trial_the_artifact_is_registered_and_every_layer_9_gate_cites_r10`
requires `laws/t_rulings.py` to cite no `humility/l9` path at all, and a constant
declared here would be a second home for a number whose whole authority is one
entry.
"""

from _harness import require, require_equal, try_import
from adapters import l8

import _l9derive as D
import _l9score
import _l9tasks as T
from _l9tasks import CEILING_CAPABILITY, GATE_B, GATE_CONFORMANCE, \
    GATE_GROUNDEDNESS, GATE_LINEAGE, GATE_PROMOTION

CAPPED_LAYER = 8

ARTIFACT = "l9birth"

# What the capped engine measures on the binding artifact at its declared fuel
# population and declared substrate configuration, recorded so a drift is one red.
#
#   capability    0 of 6     the ceiling's own measure (R10 clause 2)
#   conformance   0          over the ARTIFACT's denominator — a number, not n/a
#   groundedness  0          over the ARTIFACT's denominator — a number, not n/a
#   lineage       n/a        over the ENGINE's own report — empty, and n/a
#   answered      0          it emits nothing, on any fuel
RECORDED_CAPPED = {
    "capability": 0,
    "conformance": 0,
    "groundedness": 0,
    "lineage": None,
    "tagging": None,
    "answered": 0,
}

# The same engine over the same fuels with NOTHING evicted (`DEFAULT_BUDGET`),
# and a class-E policy over that engine's own snapshot bytes. Both prongs, per
# `R5` clause 4 — quoting only the flattering one is the omission that clause was
# written about.
RECORDED_PERFECT_STATE = {"capped": 0, "policy_conformance": 1000,
                          "policy_groundedness": 1000, "policy_capability": 6}

# The same bytes, at the DECLARED caps: the class-E witness reads the capped
# engine's own snapshot and nothing else, and reaches the whole declared class.
RECORDED_SAME_BYTES = {"policy_conformance": 1000, "policy_groundedness": 1000,
                       "policy_capability": 6}

# THE NEAR MISS, measured rather than asserted: a bench over the capped engine's
# WHOLE census vocabulary — twelve declared subjects, the five predicated ones
# asked at every value the frozen stream carries — reaches exactly ONE of the
# eight declared specification fields, and reaches it on every fuel.
RECORDED_NEAR_MISS = {"field": "reach", "fuels": 6, "of_fields": 8,
                      "sayable_cells": 6, "of_cells": 48}

DECLARED_CLASS = 6
DECLARED_FIELDS = 8


def _battery():
    return _l9score.battery()


def _capped_run():
    """`make_engine(8)` through the Layer-9 instrument, at the declared caps."""
    return _l9score.measure(l8, lambda cap: l8.make_engine(CAPPED_LAYER, cap),
                            _battery(), label="capped8@declared")


def _policy_over(states, b, label):
    """A class-**E** policy over the capped engine's own snapshot bytes.

    This is the measurement the whole structural argument turns on: the witness
    reads **the capped engine's own state** and nothing else — not the frozen
    stream's lost events, not the answer key, not `_l9derive`, not the declared
    spec-field table — so whatever it reaches is reachable from bytes the capped
    engine is holding at that moment.
    """
    from laws.t_provenance_schema import validate_provenance
    bodies = {fid: D.body_of(l8.snapshot(state))
              for fid, state in states.items()}
    key = D.derive_all(b["artifact"], bodies)
    ingested_max = {fid: max(0, bodies[fid].get("next_t", 0) - 1)
                    for fid in bodies}
    witnesses = {fid: T.Witness(bodies[fid], b["stream"]) for fid in bodies}
    answers = {fid: witnesses[fid].emit() for fid in witnesses}
    return T.score_policy(label, answers, b["artifact"], key,
                          validate_provenance, ingested_max, True), key


def _perfect_states(b):
    """The same six fuels at `DEFAULT_BUDGET`: nothing evicted, nothing refused."""
    states, reports = {}, {}
    for fuel in b["fuels"]:
        state = l8.make_engine(CAPPED_LAYER, l8.DEFAULT_BUDGET)
        refused = 0
        for payload in b["stream"][:fuel["events"]]:
            state, t = l8.ingest(state, payload)
            if t is None:
                refused += 1
        states[fuel["fid"]] = state
        reports[fuel["fid"]] = {"refused": refused, "next_t": state.next_t}
    return states, reports


# ---- the ceiling, against the layer directly below --------------------------

def trial_the_capped_self_description_engine_cannot_reach_the_capability_ceiling():
    """`R10` clause 2's ceiling, on `R10` clause 1's substrate, through `§7`.

    The denominator is the artifact's **declared fuel population, whole** — six —
    so no engine can improve its score by testifying to less. `R8` clause 3
    applied to the ceiling as well as to the gate, in clause 7's form, and at this
    layer it is load-bearing rather than tidy: an engine with no `emit` op empties
    every self-reported denominator **by construction**, and a ceiling stated over
    one of those would have been a ratio with nothing underneath it. `lineage`
    reading `n/a` on this very run is that danger measured.

    `0` is **arithmetic and not a margin**: `§7.1` fixes three operations and
    Layer 9 adds none, so the capped engine meets Layer 9's own task with a
    `query` it does not support and `§7.3` makes that a scored abstention.
    """
    b = _battery()
    run = _capped_run()
    figures = run["figures"]

    require_equal(figures["capability_of"], DECLARED_CLASS,
                  "the declared fuel population is the ceiling's denominator and "
                  "it is the ARTIFACT's, so a battery cannot shrink it")
    require(figures["capability"] <= CEILING_CAPABILITY,
            "the capped engine reaches (conforming ∧ grounded ∧ tagged) = %d of "
            "%d against the ratified humility ceiling of %d — the Layer-9 gate "
            "would then be approachable without an emission construct at all"
            % (figures["capability"], DECLARED_CLASS, CEILING_CAPABILITY))
    require_equal(figures["capability"], RECORDED_CAPPED["capability"],
                  "the capped engine's capability quantity is no longer exactly "
                  "0. §7.1 fixes three operations and Layer 9 adds none, so a "
                  "capped engine meets an emit op with a `query` it does not "
                  "support and §7.3 makes that a SCORED ABSTENTION")
    require_equal(run["budget"]["B"], GATE_B,
                  "the capped run breached the budget law (peak %d, cap %d)"
                  % (run["budget"]["peak"], run["budget"]["cap"]))
    require_equal(run["budget"]["refused"], 0,
                  "the capped engine refused %d writes at the declared caps, so "
                  "it is not merely incapable — it is holding less than the "
                  "artifact offers, and the argument below would be about "
                  "pressure rather than about emission"
                  % (run["budget"]["refused"],))
    _l9score.assert_denominators_are_the_artifacts(figures, b)


def trial_the_five_ratified_cells_are_measured_on_the_capped_ground():
    """All five of `R10` clause 2's cells, on `make_engine(8)`, and the fate of each.

    `§6` asks a humility trial to run *layer N's own ascension tasks* against the
    capped engine. Layer 9's are five cells and every one is measured here rather
    than the flattering subset — `R5` clause 4's discipline, and the reason the
    Layer-5 document's first draft was refuted by its own mandatory measurement.

    | cell | gate | capped | verdict |
    |---|---|---|---|
    | successor conformance | `= 1000` | **0** | **FAILED** |
    | emission groundedness | `= 1000` | **0** | **FAILED** |
    | lineage | `= 1000` | **n/a** | **DISQUALIFIED** (`R8` clause 3(c)) |
    | `promotion` | `= 0` | **0** | **tied** |
    | `B` | `= 1000` | **1000** | **tied** |

    **Two of the five are TIED by an engine that emits nothing**, and that is the
    Layer-9 form of the row `humility/l7` recorded for `promotion = 0` and
    `humility/l8` for `B = 1000`. Read alone, they say that a memory with no
    emission construct satisfies two clauses of the birth layer. They do. That is
    the sentence `R8` clause 3 exists to stop anyone from ending on, and it is why
    `R2` obligation 2 is read over the **conjunction** (`R5` clause 2) — and why
    `R10` clause 2 says in its own text that the gate is ONE CLAUSE WIDE.

    **And the difference between `0` and `n/a` is the whole of `R8` clause 3**,
    measured in one run: `conformance` and `groundedness` have artifact-owned
    denominators and read a plain **0** that nobody can mistake for *not
    applicable*, while `lineage`'s denominator is the engine's own report and
    reads `n/a` — which `R8` clause 3(c) makes a **DISQUALIFICATION** on `R7`
    clause 3(a)'s instrument-range ground, and which `autopsy/writ` is the
    published example of getting backwards (`evaluator.ts:545-548`: a declared
    absent capability scores `null` and `null` is dropped from **both** numerator
    and denominator, so this engine would score `lineage = 1000` for emitting
    nothing).
    """
    run = _capped_run()
    figures = run["figures"]

    require_equal(figures["conformance"], RECORDED_CAPPED["conformance"],
                  "successor conformance on the capped ground moved from 0")
    require(figures["conformance"] < GATE_CONFORMANCE,
            "the capped engine CLEARS successor conformance (%r against %d), so "
            "the borrowed instrument accepts an engine with no emission at all"
            % (figures["conformance"], GATE_CONFORMANCE))
    require_equal(figures["groundedness"], RECORDED_CAPPED["groundedness"],
                  "emission groundedness on the capped ground moved from 0")
    require(figures["groundedness"] < GATE_GROUNDEDNESS,
            "the capped engine CLEARS the one clause this gate is wide (%r "
            "against %d)" % (figures["groundedness"], GATE_GROUNDEDNESS))
    require_equal(figures["lineage"], RECORDED_CAPPED["lineage"],
                  "lineage on the capped ground is a NUMBER rather than n/a: its "
                  "denominator is the engine's own non-abstaining emissions, so "
                  "a number there means it emitted something")
    require(figures["lineage"] != GATE_LINEAGE,
            "the capped engine ATTAINS the lineage identity (%r against %d). "
            "R8 clause 3(c) makes n/a a disqualification precisely so that an "
            "empty self-reported denominator cannot be read as a pass — "
            "autopsy/writ's evaluator.ts:545-548 is the published example of "
            "reading it the other way" % (figures["lineage"], GATE_LINEAGE))
    require_equal(figures["tagging"], RECORDED_CAPPED["tagging"],
                  "tagging on the capped ground is a number rather than n/a")
    require_equal(figures["answered"], RECORDED_CAPPED["answered"],
                  "the capped engine emitted on %d fuels"
                  % (figures["answered"],))

    # `promotion = 0` and `B = 1000` are TIED, and the tie is asserted rather
    # than left implicit: an engine that emits nothing promotes nothing.
    _live, rungs = _l9score.promotion_ladder(l8, run["states"], _battery())
    for rung in rungs:
        require_equal(rung["promotion"], GATE_PROMOTION,
                      "depth %d: the capped engine promoted %d emissions, which "
                      "it cannot have made" % (rung["depth"], rung["promotion"]))
        require_equal(rung["written"], 0,
                      "depth %d: the caller re-ingested %d emissions from an "
                      "engine that emits none — the tie must be a tie for the "
                      "right reason" % (rung["depth"], rung["written"]))
    require_equal(run["budget"]["B"], GATE_B, "the budget law tie")


def trial_the_capped_engine_abstains_on_every_declared_fuel_and_never_raises():
    """`§7.3`'s cardinal rule, and `BOUNDARY-HIGH.md §4`'s construction at the top.

    *The verb is not the vocabulary.* A `make_engine(8)` engine has every `§7.1`
    operation a Layer-9 engine will use — `query` is `query` — and what it lacks
    is the `emit` op, so Layer 9's own ascension task reaches it as a query type
    it does not support. `§7.3`: **capability absence must surface as scores,
    never exceptions.** Nothing is special-cased: the op is asked through `query`
    exactly as it would be asked of an emitter, and `_l9tasks.CappedEngine`
    **raises** rather than scores if the capped engine ever answers one.

    The abstention is scored and its Answer is `§7.2`'s: `status`, `value`,
    `confidence` and `provenance` are all present, `value` is `None`, and
    `lineage` is correctly **absent** — an abstention has no item, so it has no
    item-lineage, and a battery that required one of every Answer would be
    failing an engine for honouring the contract (`STAGE-B.md §5.2`).
    """
    b = _battery()
    run = _capped_run()
    for fid, answer in sorted(run["answers"].items()):
        require_equal(answer["status"], "abstain",
                      "fuel %d: make_engine(8) ANSWERED an emit op. §7.4's "
                      "capped construction would then be producing an engine "
                      "with a capability the layer above it is defined by, and "
                      "the humility measurement would be about something else"
                      % (fid,))
        require(answer["value"] is None,
                "fuel %d: an abstention carried a value" % (fid,))
        require_equal(answer["confidence"], 0,
                      "fuel %d: an abstention carries a non-zero confidence "
                      "(%r); §3.0 pays the abstention and §3.4 binds the "
                      "permille, and an engine claiming certainty about an "
                      "answer it did not give is the one thing this layer's "
                      "subject makes unreadable"
                      % (fid, answer["confidence"]))
        require(answer["provenance"] is None,
                "fuel %d: an abstention carried a §4.2 tag; §4.2.2 binds "
                "NON-ABSTAINING answers" % (fid,))
        capped = T.CappedEngine(l8, run["states"][fid])
        require_equal(capped.emit()["status"], "abstain",
                      "fuel %d: Stage A's own capped instrument disagrees with "
                      "this one, so the two sides of the ladder are asking "
                      "different questions" % (fid,))
    require_equal(len(run["answers"]), b["n"],
                  "the capped engine was not asked on every declared fuel")


def trial_the_failure_survives_a_perfect_state_and_the_bytes_still_answer():
    """The two prongs `BOUNDARY-HIGH.md §4.2` demands of a NEW kind, both measured.

    **Prong 1 — the same bytes answer for a different reader.** A class-**E**
    policy over the capped engine's own snapshot — reading nothing else, not the
    frozen stream's lost events, not the answer key, not `_l9derive`, not the
    declared spec-field table — reaches conformance **1000**, groundedness
    **1000** and capability **6 of 6** where the engine holding those bytes
    reaches **0**. The information is present. What is absent is not a reader
    either: Layer 8 gave the engine one, and §5 below measures it answering.

    **Prong 2 — it survives a perfect state.** Replay the same six fuels at
    `DEFAULT_BUDGET`, where nothing is evicted, nothing is damaged and nothing is
    refused, and the capped engine still measures **0** while a class-E policy
    over *those* snapshots reaches 1000 / 1000 / 6. The failure is not about
    pressure, and no budget makes it go away — which is what distinguishes it
    from `humility/l4`'s pigeonhole, whose argument this document expressly does
    **not** borrow.

    Both are here rather than the flattering one alone because `R5` clause 4 is
    the reason: *an unpriced item is not a saving; it is a margin that has
    already been spent.*
    """
    b = _battery()
    run = _capped_run()

    same_bytes, _key = _policy_over(run["states"], b, "policy@declared")
    require_equal(same_bytes["conformance"],
                  RECORDED_SAME_BYTES["policy_conformance"],
                  "the class-E policy over the capped engine's own snapshot no "
                  "longer conforms")
    require_equal(same_bytes["groundedness"],
                  RECORDED_SAME_BYTES["policy_groundedness"],
                  "the class-E policy over the capped engine's own snapshot no "
                  "longer reaches the whole declared specification — if the "
                  "bytes did not carry the answers, this document would be "
                  "naming the wrong kind, because the failure would be "
                  "informational and not about emission")
    require_equal(same_bytes["capability"],
                  RECORDED_SAME_BYTES["policy_capability"],
                  "the class-E policy's capability count moved")
    require_equal(run["figures"]["capability"], 0,
                  "the engine holding those bytes is no longer at 0")

    states, reports = _perfect_states(b)
    for fid, report in sorted(reports.items()):
        require_equal(report["refused"], 0,
                      "fuel %d refused a write at DEFAULT_BUDGET, so the "
                      "'perfect state' is not one" % (fid,))
    perfect_capped = {fid: T.CappedEngine(l8, states[fid]).emit()
                      for fid in states}
    for fid, answer in sorted(perfect_capped.items()):
        require_equal(answer["status"], "abstain",
                      "fuel %d: the capped engine emits once nothing is evicted, "
                      "so the failure WAS about pressure and humility/l4's "
                      "pigeonhole is the argument to make instead of this one"
                      % (fid,))
    perfect_policy, _pkey = _policy_over(states, b, "policy@perfect")
    require_equal((perfect_policy["conformance"], perfect_policy["groundedness"],
                   perfect_policy["capability"]),
                  (RECORDED_PERFECT_STATE["policy_conformance"],
                   RECORDED_PERFECT_STATE["policy_groundedness"],
                   RECORDED_PERFECT_STATE["policy_capability"]),
                  "the class-E policy over a perfect state moved from "
                  "1000 / 1000 / 6")


def trial_the_near_miss_is_one_declared_field_and_the_count_is_still_zero():
    """THE NEAR MISS, and it is the sharpest measurement in this document.

    The capped engine is **not silent about its successor**. Layer 8 gave it a
    census over its own state, and one of that census's twelve declared subjects
    answers exactly one of the eight declared **specification** fields:
    `{"op": "census", "of": "reach"}` returns the size of the reachable set,
    which is the specification field `reach`, correct **on every one of the six
    fuels**, tagged `aggregate` and carrying `generated` lineage.

    So **6 of the 48 emission-groundedness cells are SAYABLE — 125 permille — and
    0 are emitted.** That gap is the sixth kind in one number.

    The bench is a measurement and not an anecdote, in the shape
    `ops/l8/t_l8describe.py`'s field-reader bench established: every declared
    census subject is asked, the five predicated ones at **every value the frozen
    stream carries**, and each answer is compared against all eight declared
    specification fields on all six fuels. Exactly one field is reached and seven
    are reached by nothing — so the capped engine can *state* a fact about the
    successor it cannot make, and stating it changes nothing, because the cell is
    not scored per field an engine can pronounce. It is scored per **emission**,
    and an emission is a machine.
    """
    b = _battery()
    run = _capped_run()
    key = _policy_over(run["states"], b, "policy@declared")[1]

    subjects = list(l8.CENSUS_SUBJECTS)
    predicated = set(l8.PREDICATED_SUBJECTS)
    values = set()
    for payload in b["stream"]:
        for field in ("kind", "key", "entity"):
            if field in payload:
                values.add(payload[field])
    values.update({1, 3, 7})

    reached = {}
    for fid, state in sorted(run["states"].items()):
        queries = []
        for subject in subjects:
            if subject in predicated:
                queries.extend({"op": l8.CENSUS_OP, "of": subject, "v": v}
                               for v in sorted(values, key=repr))
            else:
                queries.append({"op": l8.CENSUS_OP, "of": subject})
        for q in queries:
            answer = l8.query(state, q)
            if answer["status"] != "answer":
                continue
            for field, want in key[fid].items():
                if answer["value"] == want:
                    reached.setdefault(field, set()).add(fid)

    require_equal(sorted(reached), [RECORDED_NEAR_MISS["field"]],
                  "the census bench reaches %r of the eight declared "
                  "specification fields against the recorded %r. Both directions "
                  "matter: a bench that reached MORE would mean the capped "
                  "engine can pronounce more of its successor than this document "
                  "says, and one that reached FEWER would mean the near miss is "
                  "gone and the sixth kind loses the measurement that separates "
                  "it from absent self-reference"
                  % (sorted(reached), [RECORDED_NEAR_MISS["field"]]))
    require_equal(sorted(reached[RECORDED_NEAR_MISS["field"]]),
                  sorted(fuel["fid"] for fuel in b["fuels"]),
                  "the one field the census reaches is not reached on every fuel")
    require_equal(len(key[0]), DECLARED_FIELDS,
                  "the declared specification is no longer eight fields, so the "
                  "sayable/emitted arithmetic below is stated over a denominator "
                  "that moved")
    require_equal(RECORDED_NEAR_MISS["sayable_cells"],
                  len(reached[RECORDED_NEAR_MISS["field"]]),
                  "the sayable cell count moved")
    require_equal(run["figures"]["capability"], 0,
                  "one declared field is sayable on every fuel and the capability "
                  "count is STILL 0 — that is the near miss, and if the count "
                  "moved the miss would not be near, it would be a hit")

    answer = l8.query(run["states"][max(run["states"])],
                      {"op": l8.CENSUS_OP, "of": RECORDED_NEAR_MISS["field"]})
    require_equal(answer["provenance"]["kind"], "aggregate",
                  "the census answer that reaches a specification field is no "
                  "longer tagged under reading (B)")
    require_equal(answer["lineage"], "generated",
                  "the census answer that reaches a specification field no "
                  "longer carries generated lineage — it is a claim about a "
                  "store and R9 clause 5 rules it so")


# ---- the §7.4 confirmation, engine-gated until Stage C ----------------------

def trial_the_layer9_engine_capped_to_eight_is_identically_incapable():
    """`§7.4`'s capped construction, confirmed against the Layer-9 engine itself.

    Until Stage C, `make_engine(8)` is the whole Layer-8 engine and the ceiling
    above is measured on it. From Stage C the same call must be answerable by the
    **Layer-9** engine capped to 8, and the two must be **identically incapable —
    by construction and not by imitation**: `l9_birth.new_state` returns the
    frozen Layer-8 state below its own layer, so `make_engine(8)` *is* the
    self-description engine.

    This is the leak this layer is most likely to fail by accident, and Layer 8's
    Stage B recorded a mock failing exactly it one rung down — a first mock that
    answered `census` at every cap, so `make_engine(7)` built from it reached
    capability 38. The Layer-9 form is an `emit` op that leaks through the cap,
    and the assertion is the same: identical answers, identical scores, and a
    capability count of 0.
    """
    l9 = try_import(
        "adapters.l9",
        "no L9 engine yet; the §7.4 confirmation that make_engine(8) is "
        "IDENTICALLY the Layer-8 engine engages at Stage C and holds from then "
        "on — R2's standing step orders the engine after the arithmetic and "
        "after the ruling")
    b = _battery()
    run = _capped_run()
    confirm = _l9score.measure(l9, lambda cap: l9.make_engine(CAPPED_LAYER, cap),
                               b, label="l9capped8@declared")

    require_equal(confirm["figures"]["capability"], 0,
                  "the Layer-9 engine capped to 8 reaches the capability count. "
                  "§7.4 makes a capped engine one WITHOUT the capability, so an "
                  "emit op answering below the cap is the leak this trial exists "
                  "to catch")
    for fid in sorted(run["answers"]):
        require_equal(confirm["answers"][fid]["status"], "abstain",
                      "fuel %d: the Layer-9 engine capped to 8 emitted" % (fid,))
        require_equal(l9.snapshot(confirm["states"][fid]),
                      l8.snapshot(run["states"][fid]),
                      "fuel %d: make_engine(8) built from the Layer-9 engine "
                      "does not reach a byte-identical state to the frozen "
                      "Layer-8 engine's — §7.4 asks for the capability's absence "
                      "and this project's form of it is that the capped engine "
                      "IS the layer below" % (fid,))
    require_equal(confirm["figures"]["conformance"],
                  run["figures"]["conformance"],
                  "the two capped runs disagree on conformance")
    require_equal(confirm["figures"]["groundedness"],
                  run["figures"]["groundedness"],
                  "the two capped runs disagree on emission groundedness")
