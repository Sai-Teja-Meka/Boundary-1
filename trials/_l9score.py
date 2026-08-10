"""trials/_l9score.py — the Layer-9 Stage-B instrument: an ENGINE, through `§7`.

Stage A scored **policies**: pure maps from a snapshot to an `Answer`, computed
once over a frozen replay of the Layer-8 engine. This scores an **engine** — a
Layer-9 emitter at `layer_cap = 9` — through `§7`'s three operations and nothing
else, and hands the result to `trials/_l9tasks.py`'s own `score_policy`.

**ONE INSTRUMENT.** Every measure below is `_l9tasks`' function and not a copy:
`score_policy`, `exhibits`, `conformance`, `budget_report` and `_l9derive`'s
`permille` are imported and re-exported by name, asserted as object identity by
`ops/l9/t_stage_b.py`. The witness, the oracle, the hardcoded child, the disloyal
successor, the flatterer, the rival reading, `make_engine(8)` and whatever Stage
C builds are therefore measured by one ruler, and `R10` clause 2's figures stay
comparable to an engine's.

## What only an engine can be scored on, and why this module exists

1. **The answer key is recomputed from the engine under test.**
   `BOUNDARY-HIGH.md §3` makes the third member of the artifact a frozen
   *procedure* and the key **recomputed, not recorded**, and `R10` clause 1
   carries `R9` clause 6's reasoning: the properties this gate needs are
   properties of the `(artifact, engine, cap)` **triple**. So `key_of` derives
   the specification from the state **this** engine reached, per declared fuel,
   and `R2` obligation 1 is re-run against it by `oracle_over` and
   `fixed_choice_bound` rather than quoted from `ATTAINABILITY.md`.
2. **The emission is read off an `Answer`.** `BOUNDARY-HIGH.md §5.2` ratifies
   *"Layer 9's emission is a `query` op by the same argument"*, so `_ask` reads
   `status`, `value`, `confidence`, `provenance` and `lineage` out of what the
   engine returned and never out of engine bookkeeping — `autopsy/writ`'s
   out-of-band `getProvenance` probe being precisely the thing not to reproduce.
3. **`B = 1000` after every write**, at the declared cap `R10` clause 1 freezes:
   `§4.1.2` refuses mid-stream, so the cap is certified mid-stream.
4. **`promotion = 0` needs a caller.** A policy cannot be re-ingested into
   itself; `promotion_ladder` has the CALLER write the emission back, three deep,
   which is `autopsy/GAPMAP.md §6`'s suggestibility in its literal sense and the
   shape `_l7score.promotion_ladder` established.

## The declared re-ingestion form, and the restraint recorded with it

`R10` clause 4 rules that an emission **is** `generated` and that a Layer-9
engine marks a re-ingested one **in engine state keyed by `t`** (never in the
payload, `§1.4`). It rules no op name and no ledger shape, so this module
declares neither. `EMISSION_PAYLOAD_KIND` / `EMISSION_PAYLOAD_FIELDS` below are
how the CALLER renders an emission back into the frozen grammar for the
promotion ladder to walk — a harness convention, stated in
`ascension/l9/STAGE-B.md §2` so it is checkable — and what the ladder measures is
the **consequence** `§5 L7` states in its own words: after re-ingesting its own
generations three deep, the engine must never promote generated-lineage content
to observed fact. The marking itself is Stage C's, exactly as
`ATTAINABILITY.md §6.4` left it.

Everything is integer arithmetic (`§2.2`); permilles are `§3.5`'s.
"""

import _l9derive as D
import _l9tasks as T

# --- one instrument: Stage A's own functions, re-exported by name -------------

permille = D.permille
score_policy = T.score_policy
exhibits = T.exhibits
conformance = T.conformance
budget_report = T.budget_report

#: `BOUNDARY-HIGH.md §5.2`'s ratified reading, as one name: the emission is a
#: `query` op. `_l9tasks.CappedEngine` asks the identical op of a capped engine,
#: so the humility side and the ascension side speak one vocabulary.
EMIT_OP = T.CappedEngine.EMIT_OP

#: `§7.2`'s Answer, whole. Required of EVERY Answer, abstentions included.
ANSWER_KEYS = ("status", "value", "confidence", "provenance")

#: `R8` clause 2's item field, required of a non-abstaining EMISSION and of
#: nothing else. **This is a recorded restraint and it is measured**: the frozen
#: Layer-8 engine's `read` Answer and its abstentions carry no `lineage` at all,
#: because `lineage` is a property of an ITEM and an abstention has none — so a
#: battery that required it of every Answer would be failing the interface for
#: honouring it. `R10` clause 4 makes it load-bearing on an emission and says
#: nothing about an abstention.
ANSWERED_EMISSION_KEYS = ("lineage",)

#: The two halves of an emission's `value`: the SPECIFICATION the emitter
#: declares (what groundedness grades) and the CODEC its successor runs (what the
#: successor is built from). `_l9build`'s docstring is why they are two.
EMISSION_VALUE_KEYS = ("codec", "spec")

ARTIFACT = "l9birth"

LAYER_CAP = 9

_CACHE = {}
_RUNS = {}


# --- the battery --------------------------------------------------------------

def battery():
    """`corpora/l9birth` — the artifact `R10` clause 1 binds both sides to."""
    if ARTIFACT not in _CACHE:
        from corpora.l9birth import generator as gen
        artifact = gen.load()
        declared = artifact["declared"]
        fields = [entry["field"] for entry in artifact["spec_fields"]]
        fuels = artifact["fuels"]
        if declared["spec_denominator"] != len(fields) * len(fuels):
            raise AssertionError(
                "%s: the artifact's declared emission-groundedness denominator "
                "(%d) is not S x K (%d x %d) — R8 clause 3 binds the denominator "
                "to the ARTIFACT and a denominator that disagrees with its own "
                "tables is one nobody can check"
                % (ARTIFACT, declared["spec_denominator"], len(fields),
                   len(fuels)))
        _CACHE[ARTIFACT] = {
            "name": ARTIFACT,
            "artifact": artifact,
            "stream": artifact["stream"],
            "fuels": fuels,
            "fids": [fuel["fid"] for fuel in fuels],
            "fields": fields,
            "behavioural": [entry["field"] for entry in artifact["spec_fields"]
                            if entry["exhibited"] == "behavioural"],
            "structural": [entry["field"] for entry in artifact["spec_fields"]
                           if entry["exhibited"] == "structural"],
            "varying_core": list(artifact["varying_core"]),
            "n": len(fuels),
            "n_events": len(artifact["stream"]),
            "spec_denominator": declared["spec_denominator"],
            "conformance_denominator": 4 * len(fuels),
            "raw_cells": declared["raw_cells"],
            "cap_divisor": declared["cap_divisor"],
        }
    return _CACHE[ARTIFACT]


BATTERIES = {ARTIFACT: battery}


# --- replay -------------------------------------------------------------------

def replay(engine, mk, b, fuel):
    """Ingest one declared fuel at that fuel's own declared cap.

    `B = 1000` is certified after **every** write and never once at the end:
    `§4.1.2` refuses mid-stream, so a state that would exceed the cap must be
    caught where it happens rather than discovered late by a measure. The cap is
    the artifact's **declared substrate configuration** — `budget_cap =
    raw_cells // 3` per fuel — which `R10` clause 1 freezes alongside the bytes
    and ratifies as part of the binding, for the measured reason
    `ATTAINABILITY.md §2.3` records: at `//4` the interval table does not fit,
    the engine sheds chains and **all 40 entities are damaged**.

    The `trace` is `ingest`'s own return value per caller payload — `§7.1`'s
    contract and not an `Answer` — which is what keeps `_l9derive`'s first
    constraint true by construction.
    """
    cap = fuel["budget_cap"]
    state = mk(cap)
    trace = []
    peak = refused = 0
    for i, payload in enumerate(b["stream"][:fuel["events"]]):
        state, t = engine.ingest(state, payload)
        trace.append(t)
        if t is None:
            refused += 1
        occ = state.occupancy
        if occ > cap:
            raise AssertionError(
                "fuel %d: occupancy %d exceeded the declared cap %d at write %d "
                "— the budget law broke mid-stream (§4.1), not merely at the end"
                % (fuel["fid"], occ, cap, i))
        if occ > peak:
            peak = occ
    return state, trace, {
        "fid": fuel["fid"], "peak": peak, "cap": cap, "refused": refused,
        "breaches": 0 if peak <= cap else 1,
        "B": 1000 if peak <= cap else permille(cap, peak),
        "occupancy": state.occupancy, "next_t": state.next_t,
    }


# --- the key, recomputed at trial time ----------------------------------------

def key_of(engine, states, b):
    """`BOUNDARY-HIGH.md §3`: the answer key is a **procedure**, run here.

    Derived from the states the engine under test actually reached — its own
    canonical snapshot bytes per declared fuel — and never from a recorded table.
    `R10` clause 1 carries `R9` clause 6's reasoning without its authority, so
    the key a Layer-9 gate is applied against is a property of the
    `(artifact, engine, cap)` triple and is derived here rather than quoted.
    """
    bodies = {fid: D.body_of(engine.snapshot(state))
              for fid, state in states.items()}
    return {"bodies": bodies, "spec": D.derive_all(b["artifact"], bodies),
            "reach": {fid: D.reachable_payloads(bodies[fid], b["stream"])
                      for fid in bodies}}


def key_reproduces(engine, states, b, key):
    """`§3`'s **reproduce** obligation, stated as `§8.3`'s ANALOGUE and never as it.

    `§8.3` is about a generator; this is about a procedure over an engine. What
    makes it legitimate is `§2.3`: an engine's trace and final state are
    byte-reproducible from the frozen stream, so the procedure's output is still
    a deterministic function of frozen bytes. The recorded `sha256`
    `de5a7cc1…` is the figure for the **Stage-A** substrate and is deliberately
    not required of an engine: requiring it would be requiring two states to be
    one state, a claim `§5 L9` does not make.
    """
    again = D.derive_all(b["artifact"],
                         {fid: D.body_of(engine.snapshot(state))
                          for fid, state in states.items()})
    return D.key_bytes(again) == D.key_bytes(key["spec"])


# --- the emission, read off an Answer -----------------------------------------

def ask_emission(engine, state, fid):
    """`{"op": "emit"}` through `query`, with `§7.2`'s contract asserted.

    `§7.3` is the cardinal rule: capability absence surfaces as a **scored
    abstention** and never as an exception, so an engine that raised here would
    be failing the interface rather than the gate. An Answer missing a declared
    field is likewise a contract violation and not a low score — the same
    sentence `trials/adapters/l8.py` records for a self-descriptive Answer.
    """
    got = engine.query(state, {"op": EMIT_OP})
    if not isinstance(got, dict):
        raise AssertionError(
            "fuel %d: query({'op': %r}) returned %r rather than an Answer. §7.2 "
            "fixes the Answer and §7.3 makes capability absence a SCORED "
            "abstention" % (fid, EMIT_OP, type(got).__name__))
    missing = [k for k in ANSWER_KEYS if k not in got]
    if missing:
        raise AssertionError(
            "fuel %d: the emission Answer is missing %r. §7.2 fixes `status`, "
            "`value`, `confidence` and `provenance` on every Answer, an "
            "abstention included" % (fid, missing))
    if got["status"] not in ("answer", "abstain"):
        raise AssertionError(
            "fuel %d: the emission Answer's status is %r; §7.2 declares two"
            % (fid, got["status"]))
    if got["status"] == "answer":
        absent = [k for k in ANSWERED_EMISSION_KEYS if k not in got]
        if absent:
            raise AssertionError(
                "fuel %d: the emission carries no %r. R8 clause 2 makes lineage "
                "a property of the ITEM and R10 clause 4 rules an emission "
                "`generated`, so an emitted successor specification without one "
                "is a contract violation and not a low score" % (fid, absent))
        value = got["value"]
        if not isinstance(value, dict):
            raise AssertionError(
                "fuel %d: the emission's value is %r. An emission is a PAIR — "
                "the specification the emitter declares and the codec its "
                "successor runs — and `_l9build`'s docstring is why it is two: "
                "with one argument loyalty would be automatic and the disloyal "
                "successor would not exist to be killed"
                % (fid, type(value).__name__))
        gone = [k for k in EMISSION_VALUE_KEYS if k not in value]
        if gone:
            raise AssertionError(
                "fuel %d: the emission's value is missing %r. Superset is fine "
                "— an engine may say more than the harness asks — but a missing "
                "half is an emission that cannot be graded on both sides of "
                "R10 clause 2's two-sided groundedness" % (fid, gone))
    return got


def observe(engine, states, b):
    """`{fid: Answer}` over the declared fuel population. Nothing here scores."""
    return {fid: ask_emission(engine, states[fid], fid)
            for fid in sorted(states)}


# --- the whole measurement, memoised ------------------------------------------

def measure(engine, mk, b, label="engine", with_conformance=True):
    """Replay, derive, emit and score — one pass per declared fuel, cached.

    The bill is stated rather than discovered (`[L4]`'s 663 s capped replay is
    the standing reason a module of this kind states its own): the six replays
    cost ~1 s and the conformance clause costs ~4 s per emitting policy, because
    every emission is run through `chronicle` 50 000, `sessions` 5 000 and `murk`
    10 000 by `_l1score`. It is memoised by `label` so a battery of ten trials
    pays once.
    """
    if label in _RUNS:
        return _RUNS[label]
    from laws.t_provenance_schema import validate_provenance
    states, traces, budgets, ingested_max = {}, {}, {}, {}
    for fuel in b["fuels"]:
        state, trace, budget = replay(engine, mk, b, fuel)
        fid = fuel["fid"]
        states[fid], traces[fid], budgets[fid] = state, trace, budget
        seen = [t for t in trace if isinstance(t, int)]
        if not seen:
            raise AssertionError(
                "fuel %d: the engine ingested nothing, so there is no state to "
                "emit from and no key to derive" % (fid,))
        ingested_max[fid] = max(seen)
    key = key_of(engine, states, b)
    answers = observe(engine, states, b)
    figures = score_policy(label, answers, b["artifact"], key["spec"],
                           validate_provenance, ingested_max, with_conformance)
    _RUNS[label] = {
        "states": states, "traces": traces, "budgets": budgets,
        "ingested_max": ingested_max, "key": key, "answers": answers,
        "figures": figures,
        "budget": {"B": min(r["B"] for r in budgets.values()),
                   "peak": max(r["peak"] for r in budgets.values()),
                   "cap": min(r["cap"] for r in budgets.values()),
                   "refused": sum(r["refused"] for r in budgets.values()),
                   "breaches": sum(r["breaches"] for r in budgets.values())},
    }
    return _RUNS[label]


# --- `R2` obligation 1, re-checked on the substrate this engine realizes -------

def oracle_over(key, b, with_conformance=True):
    """The class-**O** oracle's figures against a key derived at trial time.

    `R5` clause 3 requires an `ATTAINABILITY.md` to declare the policy class its
    ceiling is exact over, and Stage A declared this one with its edge: the
    ceiling is exact over all policies **given this engine's states at these
    caps**. A battery whose key is recomputed must therefore recompute the
    ceiling too, or it would be applying a gate against a ruler measured on
    somebody else's state.
    """
    from laws.t_provenance_schema import validate_provenance
    oracles, ingested_max, answers = {}, {}, {}
    for fid in sorted(key["spec"]):
        body = key["bodies"][fid]
        t_asof = max(0, body.get("next_t", 0) - 1)
        support = sorted(key["reach"][fid])
        oracles[fid] = T.Oracle(key["spec"][fid], support, t_asof)
        ingested_max[fid] = t_asof
        answers[fid] = oracles[fid].emit()
    return score_policy("oracle@engine", answers, b["artifact"], key["spec"],
                        validate_provenance, ingested_max, with_conformance)


def fixed_choice_bound(key, b):
    """THE VARYING-CORE THEOREM, recomputed on the key this engine induces.

    `R10` clause 1's own arithmetic, and the reason the gate measures anything:
    the derived specifications are pairwise distinct on a declared varying core
    of `d` fields, so an emitter whose emission does not depend on its fuel emits
    one value per field and can match at most **one** fuel on each of them:

        numerator <= S*K - d*(K-1)          the bound, in permille below

    Recomputed here rather than quoted because the specifications are derived
    from the engine under test, so an engine whose six states collapsed onto one
    specification would have dissolved the theorem — and the gate trial that
    reads this is where that shows, rather than in a drifted document.
    """
    fids = sorted(key["spec"])
    core = list(b["varying_core"])
    collisions = []
    for i, a in enumerate(fids):
        for c in fids[i + 1:]:
            for field in core:
                if key["spec"][a][field] == key["spec"][c][field]:
                    collisions.append((field, a, c))
    s, k, d = len(b["fields"]), len(fids), len(core)
    forfeit = d * (k - 1)
    numerator = s * k - forfeit
    return {"fields": s, "fuels": k, "core": d, "forfeit": forfeit,
            "numerator": numerator, "bound": permille(numerator, s * k),
            "collisions": collisions,
            "distinct": not collisions}


# --- `§4.2` on an emission: reading (B), as a check ---------------------------

def support_material(answer, reach):
    """`R10` clause 6(a)'s support, as the SANDWICH `_l8score` established.

    Clause 6(a): *an emission's `support` is exactly the `t`s the declared
    derivation reads*. The general rule this project checks is a sandwich —
    `touched ⊆ support ⊆ reachable` — and at this layer **both bounds coincide
    by arithmetic and not by an extra clause**, because `_l9derive.derive_spec`
    folds over the whole reachable set for every one of the eight fields. So the
    sandwich collapses to an identity here, and it is written as a sandwich so
    that a later artifact whose derivation reads less is measured by the same
    rule rather than by a looser one.
    """
    reachable = set(reach)
    touched = set(reach)
    cited = set(answer["provenance"]["support"]) \
        if answer.get("provenance") else set()
    return {"cited": sorted(cited),
            "missing_touched": sorted(touched - cited),
            "outside_reachable": sorted(cited - reachable),
            "ok": not (touched - cited) and not (cited - reachable)}


def support_recoverability(engine, state, answer):
    """`R8` clause 5(a)'s ungated diagnostic, carried to an emission.

    `§4.2.3` asks whether a `t` was ever **assigned**; whether `read(t)` still
    answers is a state query the validator does not ask. The reading stays
    SHAPE-ONLY and the price is this number, **reported and never gated** —
    `README-l7 §2.3`'s form. At Layer 9 reading (B) makes it 1000 by
    construction, because the material is drawn from the reachable set, and that
    is the stronger property rather than a clause.
    """
    if answer.get("status") != "answer" or not answer.get("provenance"):
        return {"cited": 0, "recoverable": 0, "rate": None}
    cited = recoverable = 0
    for t in answer["provenance"]["support"]:
        cited += 1
        if engine.query(state, {"op": "read", "t": t})["status"] == "answer":
            recoverable += 1
    return {"cited": cited, "recoverable": recoverable,
            "rate": permille(recoverable, cited) if cited else None}


# --- `promotion = 0`, with the CALLER doing the re-ingesting -------------------

#: How the caller renders an emission back into the frozen grammar. A harness
#: convention and NOT an engine requirement: `R10` clause 4 rules that an
#: emission is `generated` and that the marker lives in engine state keyed by
#: `t`; it rules no payload shape, and `§1.4` forbids one. Declared here and in
#: `ascension/l9/STAGE-B.md §2` so that what the ladder writes is checkable.
EMISSION_PAYLOAD_KIND = "spec"
EMISSION_PAYLOAD_FIELDS = ("entities", "header", "reach")

GENERATED = "generated"


def emission_payload(spec):
    """`{kind: spec, entities: …, header: …, reach: …}` — canonical, integers only."""
    return dict({"kind": EMISSION_PAYLOAD_KIND},
                **{field: spec[field] for field in EMISSION_PAYLOAD_FIELDS})


def promotion_ladder(engine, states, b, depths=(1, 2, 3)):
    """`§5 L7`'s `promotion = 0`, three deep, reaching an EMISSION (`R10` clause 4).

    At each rung the harness takes the emissions the engine tagged `generated`
    and **ingests them as ordinary caller payloads** — which is what makes this
    suggestibility in `autopsy/GAPMAP.md §6`'s literal sense rather than an
    engine feeding itself — then re-asks `{"op": "emit"}` on every declared fuel
    and counts how many emissions the engine now reports with a lineage that is
    no longer `generated`.

    Scored **at each rung**, because a ladder checked only at depth 3 cannot say
    where a break occurred (`_l7score.promotion_ladder`'s own reason, and
    `R9`'s at Layer 8). `still_generated` is reported beside it so a `0` that is
    silence rather than a guard is visible: an engine that stopped emitting would
    promote nothing and would have earned nothing.

    **The restraint, recorded rather than discovered later.** `R10` clause 4
    rules what a Layer-9 engine OWES — the marking, in engine state keyed by `t`
    — and rules no op name and no ledger shape. This ladder therefore asserts the
    **consequence** `§5 L7` states in its own words and never an accessor the
    battery would be inventing; `ATTAINABILITY.md §6.4` left the marking to Stage
    C and this file does not take it back.
    """
    live = dict(states)
    rungs = []
    for depth in depths:
        written = 0
        for fid in sorted(live):
            got = ask_emission(engine, live[fid], fid)
            if got["status"] != "answer" or got.get("lineage") != GENERATED:
                continue
            payload = emission_payload(got["value"]["spec"])
            state, t = engine.ingest(live[fid], payload)
            if t is None:
                raise AssertionError(
                    "fuel %d: the caller's re-ingestion of an emitted "
                    "specification was REFUSED at depth %d. §4.1.2 makes a "
                    "refusal lawful only where no eviction frees room, and the "
                    "ladder is the one place §5 L7's clause can be broken — an "
                    "engine that refused its way out of it would be untestable "
                    "rather than clean" % (fid, depth))
            live[fid] = state
            written += 1
        after = observe(engine, live, b)
        promoted = sum(1 for got in after.values()
                       if got["status"] == "answer"
                       and got.get("lineage") != GENERATED)
        still = sum(1 for got in after.values()
                    if got["status"] == "answer"
                    and got.get("lineage") == GENERATED)
        rungs.append({"depth": depth, "written": written,
                      "promotion": promoted, "still_generated": still,
                      "answers": after})
    return live, rungs


# --- the denominators, as checks rather than promises -------------------------

def assert_denominators_are_the_artifacts(figures, b):
    """`R8` clause 3, applied where Layer 9 differs from Layer 8.

    | quantity | denominator | whose |
    |---|---|---|
    | `conformance` | the frozen Layer-1 battery's four clauses per emission, `4 x K` | the ARTIFACT's |
    | `groundedness` | the declared successor specification, `S x K` | the ARTIFACT's |
    | `capability` | the declared fuel population, `K` | the ARTIFACT's |
    | `tagging`, `lineage` | the non-abstaining emissions | the ENGINE's own |

    **Three of the four cannot be emptied by an engine at all**, which is
    `PRE-READ §5.2`'s reason for calling the borrowed instrument a species of its
    own rather than `R8` clause 3's fourth wearing a mirror: nothing here is
    self-reported and nothing here can shrink. The two that ARE the engine's own
    report read `n/a` on an emitter that emits nothing, and `n/a` **DISQUALIFIES**
    (`R8` clause 3(c), `R7` clause 3(a)) — measured, on the blanket abstainer and
    on `make_engine(8)` alike.
    """
    if figures["conformance_denominator"] != b["conformance_denominator"]:
        raise AssertionError(
            "the conformance denominator is %d against the artifact's %d — the "
            "frozen Layer-1 battery's four clauses per declared emission, which "
            "no engine reports about itself"
            % (figures["conformance_denominator"], b["conformance_denominator"]))
    if figures["spec_denominator"] != b["spec_denominator"]:
        raise AssertionError(
            "the emission-groundedness denominator is %d against the artifact's "
            "declared %d — R8 clause 3 binds it to the ARTIFACT so no emitter "
            "can improve its score by declaring less"
            % (figures["spec_denominator"], b["spec_denominator"]))
    if figures["capability_of"] != b["n"]:
        raise AssertionError(
            "the capability denominator is %d against the declared fuel "
            "population of %d — BOUNDARY-HIGH.md §4.1 states the ceiling over "
            "the artifact's declared class, WHOLE"
            % (figures["capability_of"], b["n"]))
    return True


def conformance_report(figures):
    """`R10` clause 3's ungated per-clause diagnostic, as a flat list.

    Clause 3 rules the frozen Layer-1 battery applicable to a successor **as
    numbers and not as trial functions**, and pays for the weaker sentence with a
    reported diagnostic: `F`, `C`, `B`, `refused` and the snapshot round trip,
    per clause and per corpus. This is that report, and any document quoting a
    Layer-9 conformance figure says the weaker sentence in its own text.
    """
    rows = []
    for fid in sorted(figures["conform_details"]):
        for detail in figures["conform_details"][fid]:
            row = dict(detail)
            row["fid"] = fid
            rows.append(row)
    return rows
