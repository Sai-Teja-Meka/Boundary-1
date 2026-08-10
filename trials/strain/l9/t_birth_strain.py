"""strain/l9 — birth under strain: the stale self-model, dirt, determinism.

The ladder's last strain class, and it is shaped by the one thing `R10` left to
Stage C to pay for. Clause 6(b) rules that *"from the self-model alone"* is
satisfied by a **VIEW**, and rules it from measurement — but it also states the
cost in its own sentence and does not soften it:

> *"Alone" is then a property of the emitter's **committed source** … and **a
> source restriction is checkable and is not falsifiable by replay.** Every
> other clause in this ladder can be broken by a run.*

`ascension/l9` pays half of that with the **exhibited** half of two-sided
groundedness — a clause a run CAN break. This file pays the other half, which is
the half no gate clause reaches: it exhibits **the thing the view is instead of**.
A materialized self-model is not merely unnecessary here; it is *wrong one event
later*, and §1 measures that on the engine rather than asserting it from
`ATTAINABILITY.md §5`.

| strain | what it turns on |
|---|---|
| **the stale self-model** | `R10` clause 6(b): the view cannot go stale and a materialization does, on every declared fuel, DOWNWARD |
| **dirt** | `§6`'s own mandate for this class: a successor emitted from a state built on **murk's 10 000 dirty events at a third of their footprint** still passes `§5 L1`'s numbers |
| **determinism** | `§2.3`: the emission is a pure function of state, byte-identical across an independent replay and across a snapshot round trip |

**No gate constant is declared here**, for `strain/l5`'s and `strain/l8`'s reason
restated: `§5` states no Layer-9 number at all, the identities are imported from
`trials/_l9tasks.py` where `R10`'s Enforcement puts them, and the pressure is
read from the artifact rather than typed.
"""

import json

from _harness import require, require_equal

import _l9score
import _l9tasks as T
from _l9tasks import GATE_CONFORMANCE
from adapters import l9
from core.state import event_cost
from corpora.murk import generator as murk_gen

#: One ordinary event, in the artifact's own `note` grammar, ingested after an
#: emission to ask what a stored copy of that emission would then be worth. Its
#: cost is what makes the measurement move at all, so it is declared rather than
#: improvised: `ATTAINABILITY.md §5` used a probe of its own and measured fuel 4
#: at 1 388 -> 1 386; the magnitude is the probe's and the DIRECTION is the
#: engine's, which is why §1 asserts the direction and reports the magnitude.
PROBE = {"kind": "note", "text_id": "z99999", "text": "one more event",
         "importance": 1}

#: The measured movement of `reach` under one further `ingest`, per declared
#: fuel. Recorded so a drift is one red, and asserted as a DIRECTION plus these
#: figures rather than as these figures alone.
RECORDED_STALENESS = {0: (245, 245), 1: (540, 539), 2: (825, 824),
                      3: (1106, 1105), 4: (1388, 1387), 5: (1673, 1672)}

#: `§8.6`'s murk scale and the pressure this file puts it under: a third of the
#: stream's own raw episodic footprint, which is the artifact's own declared
#: `cap_divisor` applied to a corpus that is not the artifact — deliberately, so
#: the strain is dirt and volume and not the gate again.
MURK_CAP_DIVISOR = 3

#: What the emission over murk says, and what its successor does with murk's own
#: dirt. `glorp` is `§8.7`'s malformed family and it is the reason the verbatim
#: branch of the codec is exercised at all.
RECORDED_MURK = {
    "events": 10000, "raw_cells": 79446, "cap": 26482, "refused": 0,
    "occupancy": 26480, "reach": 9365, "entities": 1785, "header": 27,
    "kinds": ["attr", "link", "move", "retire", "spawn"],
    "rows": 9869, "verbatim": 131,
}


def _fuel_states(label):
    b = _l9score.battery()
    run = _l9score.measure(l9, lambda cap: l9.make_engine(9, cap), b,
                           label=label, with_conformance=False)
    return b, run


def _spec(state):
    got = l9.query(state, {"op": _l9score.EMIT_OP})
    require_equal(got["status"], "answer",
                  "the engine emitted nothing on a state it built itself")
    return got["value"]["spec"]


# ---- 1. the view, and the materialization that would have been wrong --------

def trial_the_self_model_is_a_view_and_a_materialization_goes_stale_at_once():
    """`R10` clause 6(b)'s holding, and the cost it names, both on an engine.

    Clause 6(b) rules the self-model may be a **view**, *"from measurement
    rather than from preference"*: `PRE-READ §7.3` named the refuting condition
    — *a materialized self-model that does not go stale* — and
    `ATTAINABILITY.md §5` tested it on the frozen Layer-8 engine and found that
    one further `ingest` moves the derived `reach` from 1 388 to **1 386**,
    DOWNWARD, because the write evicted two events to pay for itself.

    **That was a measurement on a substrate. This is one on the claimed engine**,
    and it is what a Stage D owes a clause a Stage A settled: the same question
    asked of the thing the ruling now governs. On every declared fuel, emit,
    keep the specification a materializing engine would have stored, ingest ONE
    ordinary event, and emit again:

      * `reach` never RISES. A write inside a cap this tight buys its own room by
        evicting, so the set the emitter can still answer for is no larger after
        the write than before it — and on five of the six fuels it is strictly
        smaller. The stored copy is a claim about a state the engine has already
        left, at the first opportunity;
      * **and the stored copy is not merely out of date, it is WRONG in the sense
        the gate measures**: the successor built from it declares a `reach` the
        emitter no longer has, which is exactly the *derived* half of `R10`
        clause 2's two-sided groundedness failing — the half that kills the
        hardcoded child, arriving at an engine that materialized instead of
        folding;
      * **and this engine holds no such copy**, asserted against its own
        canonical snapshot rather than against its source: no branch of the body
        equals the specification it just emitted. `README-l9 §0` is where the
        design says so; this is where a run could break it.

    The magnitude is the probe's and the direction is the engine's, so the
    direction is required and the figures are pinned beside it.
    """
    b, run = _fuel_states("strain-stale")
    moved = 0
    for fuel in b["fuels"]:
        fid = fuel["fid"]
        state = run["states"][fid]
        before = _spec(state)
        after_state, t = l9.ingest(state, PROBE)
        require(t is not None,
                "fuel %d: the probe write was refused, so nothing was measured. "
                "§4.1.2's refusal is for the case where no eviction frees room, "
                "and a Layer-4 write path evicts" % (fid,))
        after = _spec(after_state)

        require(after["reach"] <= before["reach"],
                "fuel %d: `reach` ROSE from %d to %d under one further ingest. "
                "A materialized self-model that grows monotonically would be the "
                "condition PRE-READ §7.3 named as refuting R10 clause 6(b), and "
                "the ruling was taken on its absence"
                % (fid, before["reach"], after["reach"]))
        want_before, want_after = RECORDED_STALENESS[fid]
        require_equal((before["reach"], after["reach"]), (want_before, want_after),
                      "fuel %d: the recorded staleness moved" % (fid,))
        if after["reach"] < before["reach"]:
            moved += 1
            successor = T.BUILD.build(T.codec_of(before), before)
            body = json.loads(successor.snapshot(successor.empty()).decode(
                "utf-8"))["body"]
            require(body["birth_record"]["reach"] != after["reach"],
                    "fuel %d: a successor built from the materialized copy "
                    "declares the reach the engine now has, so the copy did not "
                    "go stale and the measurement is not the one clause 6(b) "
                    "rests on" % (fid,))

        # And the engine keeps none of it.
        held = json.loads(l9.snapshot(state).decode("utf-8"))["body"]
        for branch, value in sorted(held.items()):
            require(value != before,
                    "fuel %d: the snapshot branch %r IS the emitted "
                    "specification. R10 clause 6(b) permits a view and this "
                    "engine declares one; a stored self-model is the thing the "
                    "measurement above shows is wrong one event later"
                    % (fid, branch))
    require(moved >= 5,
            "only %d of the six declared fuels moved under one further ingest, "
            "so the staleness this clause rests on is not being measured on "
            "most of the substrate" % (moved,))


# ---- 2. dirt: the successor of a state built on murk ------------------------

def trial_a_successor_emitted_under_murk_at_pressure_still_conforms():
    """`§6`'s own mandate for this class, at the one layer whose answer is a machine.

    The strain class exists for *"scale and stress trials over large corpora and
    dirty (murk) input"*, and the artifact the gate binds on is neither: it is
    2 400 clean events in six declared epochs, built to carry a theorem. So this
    strain takes the engine somewhere the gate never goes — **murk's 10 000
    events at a third of their own raw footprint**, `§8.7`'s four defect knobs
    included — folds a specification out of the state that survives, builds the
    successor, and asks `§5 L1`'s own numbers of it through the borrowed
    instrument.

    **The dirt is what makes it a strain rather than a bigger gate.** Murk
    carries a malformed family (`glorp`, 64 events) and shapes the pressured
    state's fold never sees, so the emitted codec's two branches are BOTH
    exercised — **9 869 rows and 131 verbatim** — and `_l9build`'s central claim
    is what has to hold for `F = 1000`: *a row is rebuilt by zipping the declared
    field names back onto the stored values and canonical JSON sorts object keys,
    so a row-coded event and a verbatim one read back as the same bytes.* An
    emitter whose codec dropped an undeclared shape, or interned a key it had not
    declared, would return something other than what was written and `§5 L1`'s
    `F = 1000` — *"any deviation is a bug, not a tolerance"* — would catch it
    here rather than on the clean stream where nothing is undeclared.

    `R10` clause 3's weaker sentence is said here as it is said everywhere a
    Layer-9 conformance figure is reported: *"passes the entire frozen L1 suite"
    is applicable to a successor as NUMBERS and not as TRIAL FUNCTIONS*, through
    `trials/_l1score.py` and the agreement trial, the frozen one right if they
    disagree.
    """
    payloads = list(murk_gen.generate(murk_gen.SEED, murk_gen.N))
    require_equal(len(payloads), RECORDED_MURK["events"],
                  "murk's frozen scale moved")
    raw = sum(event_cost(p) for p in payloads)
    require_equal(raw, RECORDED_MURK["raw_cells"], "murk's raw footprint moved")
    cap = raw // MURK_CAP_DIVISOR
    require_equal(cap, RECORDED_MURK["cap"], "the declared pressure moved")

    state = l9.make_engine(9, cap)
    refused = 0
    for i, payload in enumerate(payloads):
        state, t = l9.ingest(state, payload)
        if t is None:
            refused += 1
        require(state.occupancy <= cap,
                "occupancy %d exceeded the cap %d at write %d — the budget law "
                "broke mid-stream under dirt (§4.1)" % (state.occupancy, cap, i))
    require_equal(refused, RECORDED_MURK["refused"],
                  "murk at a third of its footprint refused %d writes; the "
                  "Layer-4 write path evicts rather than refusing and a refusal "
                  "here would be a different finding" % (refused,))
    require_equal(state.occupancy, RECORDED_MURK["occupancy"],
                  "the pressured occupancy moved")

    got = l9.query(state, {"op": _l9score.EMIT_OP})
    require_equal(got["status"], "answer",
                  "the engine abstained on a state built from 10 000 dirty "
                  "events, so §5 L9's whole subject is unmeasured under dirt")
    spec, codec = got["value"]["spec"], got["value"]["codec"]
    for field in ("reach", "entities", "header"):
        require_equal(spec[field], RECORDED_MURK[field],
                      "the murk emission's %r moved" % (field,))
    require_equal(spec["kinds"], RECORDED_MURK["kinds"],
                  "the kind vocabulary the pressured murk state recovers moved")

    successor = T.BUILD.build(codec, spec)
    ok, detail = T.conformance_clause(successor, "murk", T.l1_corpora()["murk"])
    require(ok,
            "the successor emitted from a murk-built state does not clear §5 "
            "L1's own numbers on murk: %r. R10 clause 3 reads the frozen "
            "Layer-1 battery AS NUMBERS through _l1score, the frozen one right "
            "if they disagree" % (detail,))
    require_equal((detail["F"], detail["C"], detail["B"]),
                  (T.L1_F, 1000, T.L1_B),
                  "the successor's §5 L1 figures under dirt: %r" % (detail,))
    require_equal(GATE_CONFORMANCE, 1000,
                  "conformance is an identity (R10 clause 2) and this strain "
                  "reports one clause of it under dirt, ungated")

    rows = verbatim = 0
    inner = successor.empty()
    for payload in payloads:
        inner, _t = successor.ingest(inner, payload)
    body = json.loads(successor.snapshot(inner).decode("utf-8"))["body"]
    for record in body["records"]:
        if record[0] == "r":
            rows += 1
        else:
            verbatim += 1
    require_equal((rows, verbatim),
                  (RECORDED_MURK["rows"], RECORDED_MURK["verbatim"]),
                  "the codec's row/verbatim split under murk moved; both "
                  "branches must be exercised or the byte-exactness claim is "
                  "being made about one of them")
    require(verbatim > 0,
            "no payload took the verbatim branch, so §8.7's malformed family "
            "never reached the codec and the dirt did not strain anything")


# ---- 3. determinism -----------------------------------------------------------

def trial_the_emission_is_byte_identical_across_replays_and_a_round_trip():
    """`§2.3`: an emission is a pure function of state, and nothing else.

    `strain/l8`'s third trial one layer on, and the property it protects is
    sharper here because the answer is a **machine**: two independent replays of
    the same frozen prefix must emit the same specification AND the same codec,
    and a state that came off disk must emit what the state that never left
    memory does. An emission that varied with anything but the state — an
    iteration order, a dict insertion order, a memo — would make `R10` clause 2's
    *derived* half a coin flip and `anchors/l9.json` unpinnable.

    Asserted on canonical BYTES and not on equality of dicts, because `§2.4` is
    what the anchors and the successor's own snapshot are stated in.
    """
    b, run = _fuel_states("strain-determinism")
    for fuel in b["fuels"]:
        fid = fuel["fid"]
        first = run["states"][fid]

        again = l9.make_engine(9, fuel["budget_cap"])
        for payload in b["stream"][:fuel["events"]]:
            again, _t = l9.ingest(again, payload)
        require_equal(l9.snapshot(again), l9.snapshot(first),
                      "fuel %d: two independent replays of one frozen prefix "
                      "reached different states (§2.3)" % (fid,))

        a = l9.query(first, {"op": _l9score.EMIT_OP})
        c = l9.query(again, {"op": _l9score.EMIT_OP})
        require_equal(_canon(a), _canon(c),
                      "fuel %d: two identical states emitted different "
                      "successors — an emission must be a pure function of "
                      "state (§2.1, §2.3)" % (fid,))

        restored = l9.restore(l9.snapshot(first))
        d = l9.query(restored, {"op": _l9score.EMIT_OP})
        require_equal(_canon(d), _canon(a),
                      "fuel %d: a state that came off disk emits a different "
                      "successor than the state that wrote it — `snapshot` "
                      "round-trips or Layer 1 is repealed (§5 L1, §7.1)"
                      % (fid,))
        require_equal(l9.snapshot(restored), l9.snapshot(first),
                      "fuel %d: the round trip is not byte-identical" % (fid,))


def _canon(answer):
    return json.dumps(answer, ensure_ascii=False, separators=(",", ":"),
                      sort_keys=True)
