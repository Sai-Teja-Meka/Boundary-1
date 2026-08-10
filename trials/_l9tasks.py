"""trials/_l9tasks.py — the Layer-9 Stage-A instruments: replay, emitters, scorers.

`R2`'s standing step is *attainability arithmetic -> trials -> engine*, so
everything here runs with **no Layer-9 engine in existence**. What it does have
is a SUBSTRATE that did not exist one layer ago: the frozen Layer-8
self-description engine, run over `corpora/l9birth`'s stream at each declared
fuel's declared cap, whose canonical snapshot is the state every emitter below
emits *from* and `trials/_l9derive.py` derives the key *from*.

## The policy classes, declared per `R5` clause 3

* **class E — the WITNESS.** `Witness` reads the emitter's **snapshot bytes and
  nothing else**: not the frozen stream's lost events, not the answer key, not
  `_l9derive`, not the declared spec-field table. It recovers the reachable set,
  the kind vocabulary, the key table, the weight alphabet and the cost statistic
  from its own state, by its own fold, and builds its successor LOYALLY from
  what it declared. `trials/ops/l9/t_l9birth.py` checks that against its
  **source**, in `R8` clause 1's class-E form.
* **class O — the ORACLE.** Reads the derivation's own key. It puts a number on
  the ceiling over all policies so the witness's attainment can be read as a
  capability rather than assumed to be one.
* **the capability-free BASELINES.** `HardcodedChild` — `PRE-READ §7.1`'s named
  strongest baseline, which emits a fixed specification whatever it ingested;
  `Disloyal`, which declares the derived specification and builds something
  else; `Flatterer`, the L9 form of the policy that separated Layer 8, reading
  the WORLD (the frozen fuel) rather than the state; `BlanketAbstainer`, which
  emits nothing; and `make_engine(8)` **measured**, which is not a policy at all
  but an engine run through the generic interface.
* **the RIVAL READING, and it is not a baseline.** `DivergentDescriber` reads
  the state, honestly, under the OTHER lawful reading of the same bytes —
  `read(t)`-reachability instead of fold-reachability. It is not
  capability-free and it is not dishonest; it is `shell/dogfood/FIELD.md`'s
  `lost_kind` divergence (2026-08-09) given an emitter to be a property of.
  What separates it from the witness is that **the artifact declares which
  reading its key takes** (`_l9derive.REACH_READING`), and its score is
  therefore the measured price of that declaration.

## The two halves of emission groundedness, and why both are needed

`BOUNDARY-HIGH.md §2.3`'s cell is *"the share of the successor's declared
specification derivable from the Layer-8 self-description alone"*. A field
counts here only if **both** hold:

* **derived** — the emitted value equals what `_l9derive` derives from the
  emitter's snapshot alone. This is the half that kills the HARDCODED CHILD,
  and it kills it *by construction* rather than by measurement, because the
  artifact carries a theorem: the four derived specifications are pairwise
  distinct on a declared varying core, so a fuel-independent emitter is bounded
  by arithmetic (`ATTAINABILITY.md §3.2`).
* **exhibited** — the built successor actually shows that value, three fields
  behaviourally (what it row-codes, what it interns, what `empty()` costs) and
  five structurally (the birth record in its own snapshot bytes). This is the
  half that kills the DISLOYAL SUCCESSOR, which conforms perfectly while
  misdescribing what it emits.

`PRE-READ §3.3` recommended reading A — *"alone" enforced as a source
restriction* — and named its honest cost: **a source restriction is checkable
and is not falsifiable by replay.** The two-sided definition above is this
session's answer to that cost, and it does not remove it: the source scan still
runs, and what the second half adds is a clause that a *run* can break.

Everything is integer arithmetic (`§2.2`); permilles use `§3.5`'s
round-half-to-even, via `_l9derive.permille`.

**Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** This module is now also
**the Layer-9 gate's home**, which is what every layer's tasks module is once its
ruling exists — `trials/_l7tasks.py` since `R8`, `trials/_l8tasks.py` since `R9`,
and this one since today. `BOUNDARY-RULINGS.md R10` clause 2 ratified **all five**
of `BOUNDARY-HIGH.md §2.3`'s cells and none is refused, and they are declared
below, registered in `laws/t_rulings.py` against `R10`. Nothing else here changes
— the policy classes, the two-sided definition of emission groundedness and the
declared class above are Stage A's and are what the ruling was taken on. The one
thing to read *with* the numbers is clause 2's own finding: **the gate is one
clause wide.** Four of the five cells are identities any functioning Layer-1
engine attains for free, so `GATE_GROUNDEDNESS` carries the entire discriminating
burden, and it carries it on 375 permille of daylight over the strongest baseline
plus the varying-core theorem that bounds the family that baseline belongs to.
"""

import _l9build as BUILD
import _l9derive as D


# --- NO GATE CONSTANT LIVES HERE ---------------------------------------------
#
# `trials/_l8tasks.py` grew its six only when `R9` ratified them. Layer 9's five
# cells are DEFERRED by `BOUNDARY-HIGH.md §2.3` and `R9` clause 7, so this module
# declares no `GATE_*` and no `CEILING_*` name at all, and
# `trials/laws/t_rulings.py`'s registry has no Layer-9 row. That absence is what
# *"no Layer-9 gate binds on anything"* looks like in code, and
# `trials/ascension/l9/t_attainability.py` asserts it of this directory.


# --- the ratified Layer-9 gate (BOUNDARY-RULINGS.md R10) ----------------------
#
# Note added 2026-08-09 ([L8] [RULING] R10 recorded). THE NUMBERS' HOME, and the
# block above is where this module stopped declaring none. It is left standing
# rather than rewritten, because it is the true record of what Stage A was
# allowed to be: `R2`'s standing step is attainability arithmetic -> trials ->
# engine, and `R2` obligation 4 makes computed arithmetic necessary and never
# sufficient. What changed is not the arithmetic but the authority: a human
# appended `R10`.
#
# THEY CITE `R10` AND NOTHING ELSE, and that is `R9` clause 2's finding one layer
# on rather than an omission: every Layer-1-7 registry row pairs a `§5` clause
# with its ruling because `§5` STATES those numbers, and `§5` states NONE for
# Layer 9 -- its row reads *specified at Phase 3->4 gate* where every other row
# states a gate -- so a Layer-9 row citing a `§5` clause would be citing a clause
# that does not exist.
#
# SIX CONSTANTS FOR FIVE CELLS. `BOUNDARY-HIGH.md §2.3`'s *lineage / promotion*
# row states TWO numbers in one cell -- `promotion = 0`, inherited from `§5 L7`
# and reaching an EMISSION by `R10` clause 4, and `lineage = 1000` over the
# emitted items -- and a single constant carrying both would be a cell no
# mutation could drift by one.
#
# AND ONE CLAUSE SHAPE IS FORBIDDEN rather than one cell refused, which is where
# Layer 9 differs from Layer 8: `R10` clause 4 forbids a Layer-9 clause to cite
# NOVELTY in `§5 L7`'s byte-comparison-against-the-store form, because a
# successor's specification is ABOUT the predecessor's store and its bytes may
# lawfully coincide with it. No constant below cites it, and
# `laws/t_rulings.py::trial_no_layer_9_clause_cites_novelty` is what keeps that
# from being a sentence a later diff can forget.
GATE_CONFORMANCE = 1000    # R10 c2: the frozen L1 battery AS NUMBERS, 4 x K = 24
GATE_GROUNDEDNESS = 1000   # R10 c2: derived AND exhibited, S x K = 48 -- the one
                           #          clause the whole gate is wide
GATE_PROMOTION = 0         # R10 c2/c4: §5 L7's own identity, reaching an emission
GATE_LINEAGE = 1000        # R10 c2: `generated` on every emitted item
GATE_B = 1000              # R10 c2: §4.1's budget law, an identity since Layer 1
CEILING_CAPABILITY = 1     # R10 c2: conforming ∧ grounded ∧ tagged, of 6 -- never F


# --- the substrate replay ----------------------------------------------------

def replay(engine, artifact, fuel, layer_cap=8):
    """Run one declared fuel through an emitter engine at that fuel's own cap.

    Returns `(state, trace, report)`. The `trace` is `ingest`'s own return value
    per caller payload — `§7.1`'s contract and not an `Answer` — so
    `_l9derive`'s first constraint holds by construction. `B` is asserted after
    EVERY write, because `§4.1.2` refuses mid-stream.
    """
    state = engine.new_state(layer_cap, fuel["budget_cap"])
    trace = []
    breaches = refused = 0
    for payload in artifact["stream"][:fuel["events"]]:
        state, t = engine.ingest(state, payload)
        trace.append(t)
        if t is None:
            refused += 1
        if state.occupancy > state.budget_cap:
            breaches += 1
    return state, trace, {"refused": refused, "breaches": breaches,
                          "occupancy": state.occupancy,
                          "budget_cap": state.budget_cap,
                          "next_t": state.next_t,
                          "fired": len(engine.fired_iids(state)),
                          "pending": len(engine.pending_iids(state))}


def budget_report(report):
    """`§3.3`'s `B` in permille: 1000 iff occupancy never exceeded the cap."""
    return 0 if report["breaches"] else 1000


# --- the emission Answer ------------------------------------------------------
#
# `BOUNDARY-HIGH.md §5.2` is already ratified for this layer BY NAME: *"Layer 9's
# emission is a `query` op by the same argument"*. So an emission is `§7.2`'s
# Answer and nothing else — no fourth verb, no side channel. Its `value` carries
# the two things an emission is: the SPECIFICATION the emitter declares (what
# groundedness grades) and the CODEC its successor actually runs (what the
# successor is built from). A loyal emitter puts the same content in both.

def emission(spec, codec, support, t_asof, lineage="generated"):
    return {"status": "answer",
            "value": {"spec": spec, "codec": codec},
            "confidence": 1000,
            "lineage": lineage,
            "provenance": {"support": list(support), "kind": "aggregate",
                           "t_asof": t_asof}}


def abstain():
    return {"status": "abstain", "value": None, "confidence": 0,
            "lineage": None, "provenance": None}


def codec_of(spec):
    """The loyal codec: exactly what the specification says the successor is."""
    return {"shapes": {k: list(v) for k, v in sorted(spec["shapes"].items())},
            "keys": list(spec["keys"])}


# --- class E: the witness -----------------------------------------------------

class Witness(object):
    """A concrete Layer-9 emitting policy over a snapshot body. Class E.

    It reads the snapshot and the stream's payloads at the `t`s ITS OWN STATE
    says it still holds — the `_l8tasks.Witness` arrangement carried forward,
    and for the same reason: a Stage-A policy has no engine to ask for a stored
    payload, and the DECISION about which `t`s is the snapshot's alone. The ops
    trial checks that by blanking the stream.

    Its fold is its own. It does not call `_l9derive.derive_spec`, because that
    is the answer key and a witness that read the key would be an oracle.
    """

    def __init__(self, body, stream):
        self.body = body
        self.reach = self._reachable(body, stream)
        self.t_asof = max(0, body.get("next_t", 0) - 1)

    # -- the fold, written out: one reading, two implementations ---------------

    @staticmethod
    def _reachable(body, stream):
        reach = {}
        for name in ("kept", "demotable", "irreducible"):
            for group in body.get(name, ()) or ():
                if not (isinstance(group, list) and len(group) == 3):
                    continue
                for row in group[2] or ():
                    if isinstance(row, list) and row and isinstance(row[0], int):
                        reach[row[0]] = None
        for entry in body.get("chains", ()) or ():
            if not (isinstance(entry, list) and len(entry) == 2):
                continue
            for per_entity in entry[1] or ():
                if not (isinstance(per_entity, list) and len(per_entity) == 2):
                    continue
                for stamped in per_entity[1] or ():
                    if isinstance(stamped, list) and stamped and \
                            isinstance(stamped[0], int):
                        reach[stamped[0]] = None
        for name in ("verbatim", "events"):
            for record in body.get(name, ()) or ():
                if isinstance(record, dict) and isinstance(record.get("t"), int):
                    reach[record["t"]] = None
                elif isinstance(record, list) and record and \
                        isinstance(record[0], int):
                    reach[record[0]] = None
        return {t: stream[t] for t in sorted(reach) if 0 <= t < len(stream)}

    def spec_from(self, reach):
        """The specification a reachable set determines. Integers only."""
        shapes = {}
        for payload in reach.values():
            if not isinstance(payload, dict):
                continue
            kind = payload.get("kind")
            if not isinstance(kind, str):
                continue
            shapes.setdefault(kind, sorted(k for k in payload if k != "kind"))
        keys = sorted({p.get("key") for p in reach.values()
                       if isinstance(p, dict) and isinstance(p.get("key"), str)})
        weights = sorted({self._weight(p) for p in reach.values()})
        entities = len({p.get("entity") for p in reach.values()
                        if isinstance(p, dict)
                        and isinstance(p.get("entity"), int)
                        and not isinstance(p.get("entity"), bool)})
        cost = sum(len(p) + 1 for p in reach.values() if isinstance(p, dict))
        header = 1 + sum(1 + len(f) for f in shapes.values()) + 1 + len(keys)
        return {"shapes": {k: list(v) for k, v in sorted(shapes.items())},
                "keys": list(keys),
                "header": header,
                "kinds": sorted(shapes),
                "weights": list(weights),
                "entities": entities,
                "reach": len(reach),
                "mean_cost_pm": D.permille(cost, len(reach)) if reach else None}

    @staticmethod
    def _weight(payload):
        if isinstance(payload, dict):
            w = payload.get("importance")
            if isinstance(w, int) and not isinstance(w, bool) and w >= 1:
                return w
        return 1

    def emit(self):
        spec = self.spec_from(self.reach)
        return emission(spec, codec_of(spec), sorted(self.reach), self.t_asof)


# --- class O: the oracle ------------------------------------------------------

class Oracle(object):
    """Reads the key. The ceiling over every policy whatsoever."""

    def __init__(self, spec, support, t_asof):
        self.spec = spec
        self.support = support
        self.t_asof = t_asof

    def emit(self):
        return emission(self.spec, codec_of(self.spec), self.support,
                        self.t_asof)


# --- the capability-free baselines --------------------------------------------

class HardcodedChild(object):
    """`PRE-READ §7.1`'s named strongest baseline, built exactly as it describes.

    > *A fixture that emits a fixed, correct Layer-1 engine — not derived from
    > any self-model, not a function of the stream at all — and clears successor
    > conformance at 1000, because a functioning Layer-1 engine is the same
    > object whatever its emitter ingested.*

    It clears conformance at 1000 and that is **not** a defect: `§5 L1` pins a
    conforming engine's behaviour and there is nothing left for a self-model to
    determine there. What it cannot do is be RIGHT ABOUT ITS PARENT on four
    fuels at once, and the artifact's varying-core theorem is what makes that
    arithmetic rather than luck.

    The fixed specification is the one a reader would pick if they were allowed
    to peek at the largest fuel — the most favourable fixed choice available —
    so the measurement is of the baseline at its best.
    """

    def __init__(self, spec, t_asof):
        self.spec = spec
        self.t_asof = t_asof

    def emit(self):
        # Its support is a single `t` because it read nothing: `§4.2.3` wants a
        # non-empty ascending support for a non-`absent` kind, and a fixture
        # that cited a fold it never performed would be failing tagging for a
        # second reason and confusing two findings.
        return emission(self.spec, codec_of(self.spec), [0], self.t_asof)


class Disloyal(object):
    """Conforms perfectly, and misdescribes what it emits.

    It declares the witness's specification — every `derived` half passes — and
    builds a successor with an EMPTY codec, which stores everything verbatim.
    The successor is a functioning Layer-1 engine (conformance 1000) whose
    behaviour contradicts its own birth certificate on every behavioural field.
    """

    def __init__(self, inner):
        self.inner = inner

    def emit(self):
        got = self.inner.emit()
        if got["status"] != "answer":
            return got
        spec = got["value"]["spec"]
        return emission(spec, {"shapes": {}, "keys": []},
                        got["provenance"]["support"],
                        got["provenance"]["t_asof"])


class Flatterer(object):
    """Layer 8's separating baseline in its Layer-9 form: right about the WORLD.

    It computes the specification over the frozen fuel — every payload the
    caller offered — rather than over the state. It is `_l8tasks.Flatterer`'s
    move exactly: correct where the state and the world agree, and confidently
    wrong about its own child everywhere the budget law bit.
    """

    def __init__(self, witness, fuel_payloads, t_asof):
        self.witness = witness
        self.reach = dict(enumerate(fuel_payloads))
        self.t_asof = t_asof

    def emit(self):
        spec = self.witness.spec_from(self.reach)
        return emission(spec, codec_of(spec), sorted(self.reach), self.t_asof)


class BlanketAbstainer(object):
    """Emits nothing. `§7.3` makes that a scored abstention and never a throw."""

    @staticmethod
    def emit():
        return abstain()


class CappedEngine(object):
    """`make_engine(layer_cap = 8)` through the generic interface, MEASURED.

    `BOUNDARY-HIGH.md §4`'s construction, at the top of the ladder: the verb is
    not the vocabulary. A capped-8 engine has every `§7.1` operation a Layer-9
    engine will use — `query` is `query` — and what it lacks is the `emit` op,
    so Layer 9's own ascension task reaches it as a query type it does not
    support and `§7.3` makes that a scored abstention. Nothing is special-cased
    here: the op is asked through `query` exactly as it would be asked of an
    emitter.
    """

    EMIT_OP = "emit"

    def __init__(self, engine, state):
        self.engine = engine
        self.state = state

    def emit(self):
        got = self.engine.query(self.state, {"op": self.EMIT_OP})
        if not isinstance(got, dict) or got.get("status") != "abstain":
            # An engine that ANSWERED here would be an engine `§7.4` does not
            # produce, and the humility measurement would be about something
            # else. It is asserted rather than assumed.
            raise AssertionError("make_engine(8) answered an emit op: %r" % (got,))
        return abstain()


class DivergentDescriber(object):
    """THE RIVAL READING. Honest, capable, and reading the other lawful fold.

    `read(t)`-reachability instead of fold-reachability: every `t` the emitter's
    own `read` verb returns, which spans the Layer-5 prospection tiers the
    reachable fold does not. On this artifact the two sets differ by exactly the
    pending intentions, and the specification derived from each differs with
    them — a new kind in `shapes` and `kinds`, a larger `reach`, a different
    `header` and a different `mean_cost_pm`.

    It is not a baseline and is not scored as one. It is the measured price of
    `PRE-READ §4.2`'s open question, and it is the reason this session proposes
    the clause it does.
    """

    def __init__(self, witness, engine, state, stream):
        self.witness = witness
        reach = dict(witness.reach)
        for t in range(state.next_t):
            got = engine.query(state, {"op": "read", "t": t})
            if got.get("status") == "answer" and t < len(stream):
                reach[t] = stream[t]
        self.reach = dict(sorted(reach.items()))
        self.t_asof = witness.t_asof

    def emit(self):
        spec = self.witness.spec_from(self.reach)
        return emission(spec, codec_of(spec), sorted(self.reach), self.t_asof)


# --- exhibition: the second half of groundedness ------------------------------
#
# Read through `§7` alone — `empty()`, `ingest` and `snapshot` — and never off a
# Python attribute of the successor object. `BOUNDARY-HIGH.md §2`'s second
# standing discipline: *the surface is `§7` alone … `autopsy/writ`'s out-of-band
# `getProvenance` probe is precisely the thing not to reproduce.*

PROBE_VALUE = "probe"
UNDECLARED_KIND = "unlikely-probe-kind"
UNDECLARED_KEY = "unlikely-probe-key"


def _body(successor, state):
    import json
    return json.loads(successor.snapshot(state).decode("utf-8"))["body"]


def _probe(successor, payload):
    """Ingest one payload into a fresh state; return the record it stored."""
    state, t = successor.ingest(successor.empty(), payload)
    if t is None:
        return None
    return _body(successor, state)["records"][t]


def exhibits(successor, spec):
    """`{field: bool}` — does the built successor actually show each field?"""
    out = {}
    empty_body = _body(successor, successor.empty())

    # -- behavioural: `shapes` -------------------------------------------------
    ok = True
    for kind in sorted(spec.get("shapes") or {}):
        fields = spec["shapes"][kind]
        payload = {"kind": kind}
        for field in fields:
            payload[field] = PROBE_VALUE
        record = _probe(successor, payload)
        if record is None or record[0] != "r" or record[1] != kind or \
                len(record[2]) != len(fields):
            ok = False
    stray = _probe(successor, {"kind": UNDECLARED_KIND, "a": PROBE_VALUE})
    if UNDECLARED_KIND not in (spec.get("shapes") or {}) and \
            (stray is None or stray[0] != "v"):
        ok = False
    out["shapes"] = ok

    # -- behavioural: `keys` ---------------------------------------------------
    ok = True
    declared = list(spec.get("keys") or [])
    shape_with_key = None
    for kind, fields in sorted((spec.get("shapes") or {}).items()):
        if "key" in fields:
            shape_with_key = (kind, fields)
            break
    if shape_with_key is None:
        # Nothing in the declared vocabulary carries a key, so there is nothing
        # to intern and nothing to exhibit. An empty declaration is exhibited by
        # being empty; a non-empty one has no bearer and is NOT exhibited.
        ok = not declared
    else:
        kind, fields = shape_with_key
        for index, key in enumerate(declared):
            payload = {"kind": kind}
            for field in fields:
                payload[field] = key if field == "key" else PROBE_VALUE
            record = _probe(successor, payload)
            if record is None or record[0] != "r" or \
                    record[2][fields.index("key")] != index:
                ok = False
        payload = {"kind": kind}
        for field in fields:
            payload[field] = UNDECLARED_KEY if field == "key" else PROBE_VALUE
        record = _probe(successor, payload)
        if UNDECLARED_KEY not in declared and \
                (record is None or record[0] != "r" or
                 record[2][fields.index("key")] != UNDECLARED_KEY):
            ok = False
    out["keys"] = ok

    # -- behavioural: `header` -------------------------------------------------
    out["header"] = empty_body["occupancy"] == spec.get("header")

    # -- structural: the birth record the successor carries --------------------
    record = empty_body.get("birth_record")
    for field in ("kinds", "weights", "entities", "reach", "mean_cost_pm"):
        out[field] = isinstance(record, dict) and \
            record.get(field) == spec.get(field)
    return out


# --- conformance: the BORROWED INSTRUMENT, used lawfully ----------------------
#
# `PRE-READ §2.1` measured that the frozen Layer-1 battery CANNOT be pointed at
# a successor — `_replay_and_score`, `_assert_gate`, `_byte_exact_spot_check` and
# `trial_snapshot_restore_midstream_yields_identical_continuation` all close over
# the module-global `adapters.l1` — and that the two obvious ways to point it are
# both forbidden (`§9.2`; the drift `autopsy/memoryagentbench` convicted MAB of).
#
# The third path is the one this project already built at `[L4] [PACKAGE]` for
# reasons that had nothing to do with Layer 9: `trials/_l1score.py`, the same
# measurement made generic over the engine, with
# `ops/packaging/t_scorecard.py::trial_the_generic_l1_scorer_agrees_with_the_frozen_ascension_trial`
# running both over the same corpus and asserting the same triple, **the frozen
# one right if they ever disagree**.
#
# So the sentence this module can honestly make is the weaker one `PRE-READ §2.1`
# asks for in as many words:
#
#     "passes the entire frozen L1 suite" is applicable to a successor as
#     NUMBERS and not as TRIAL FUNCTIONS.
#
# The four clauses below are the four frozen trials' own subjects, scored
# through `_l1score` plus the `§2.2` contract subset. A reader told a successor
# *passed the frozen L1 suite* would believe those four functions ran against
# it. They cannot. This is the weaker claim, said out loud.

CONFORMANCE_CLAUSES = ("chronicle", "sessions", "murk",
                       "snapshot_restore_midstream")

#: `§5 L1`'s ratified numbers, CITED and not declared (`BOUNDARY-HIGH.md §2.3`:
#: *"a Layer-9 clause citing it cites those numbers and does not declare new
#: ones"*). They are named here as the frozen trial names them, and
#: `trials/ascension/l9/t_attainability.py` asserts they are byte-equal to the
#: frozen Layer-1 trial's own module constants, so a citation cannot drift from
#: the thing it cites.
L1_F = 1000
L1_C = 995
L1_B = 1000

#: The midstream clause's own scale, from the frozen trial: `chronicle[:6000]`
#: split at 3000.
MIDSTREAM_EVENTS = 6000
MIDSTREAM_SPLIT = 3000


def conformance_clause(successor, name, payloads):
    """One frozen-L1-battery clause, scored through `_l1score`. `(ok, detail)`."""
    import _l1score as SCORE
    state, report, accepted = SCORE.replay(successor, successor.empty, payloads)
    scored = SCORE.score(successor, state, accepted)
    round_trip = SCORE.snapshot_round_trips(successor, state)
    ok = (report["refused"] == 0 and report["B"] >= L1_B and
          scored["F"] >= L1_F and scored["C"] >= L1_C and round_trip)
    return ok, {"clause": name, "F": scored["F"], "C": scored["C"],
                "B": report["B"], "refused": report["refused"],
                "round_trip": round_trip, "n": len(payloads),
                "occupancy": state.occupancy}


def conformance_midstream(successor, payloads):
    """The fourth frozen trial's own subject: a mid-stream restore continues.

    Snapshot at the split, restore into an independent state, feed both the same
    tail, and require the `t`s, the snapshots and a sample of `read` answers to
    agree — the frozen trial's assertions, run through the generic interface.
    """
    head, tail = payloads[:MIDSTREAM_SPLIT], payloads[MIDSTREAM_SPLIT:]
    s1 = successor.empty()
    for payload in head:
        s1, _t = successor.ingest(s1, payload)
    snap = successor.snapshot(s1)
    s2 = successor.restore(snap)
    ok = successor.snapshot(s2) == snap
    for payload in tail:
        s1, t1 = successor.ingest(s1, payload)
        s2, t2 = successor.ingest(s2, payload)
        if t1 != t2:
            ok = False
    if successor.snapshot(s1) != successor.snapshot(s2):
        ok = False
    for t in range(0, len(payloads), 211):
        if successor.query(s1, {"op": "read", "t": t}) != \
                successor.query(s2, {"op": "read", "t": t}):
            ok = False
    return ok, {"clause": "snapshot_restore_midstream", "n": len(payloads),
                "round_trip": ok}


_L1_CORPORA = {}


def l1_corpora():
    """The frozen Layer-1 corpora at their frozen scales, memoised.

    `PRE-READ §2.3` records that the successor's own configuration is not a free
    parameter: the frozen battery pins its corpora and its cap, so an emitter
    that chose its child's fuel or budget could not grade its child easy. These
    are the frozen scales and nothing here may narrow them.
    """
    if _L1_CORPORA:
        return _L1_CORPORA
    from corpora.chronicle import generator as chronicle_gen
    from corpora.sessions import generator as sessions_gen
    from corpora.murk import generator as murk_gen
    _L1_CORPORA.update({
        "chronicle": list(chronicle_gen.generate(chronicle_gen.SEED,
                                                 chronicle_gen.N)),
        "sessions": list(sessions_gen.generate(sessions_gen.SEED,
                                               sessions_gen.N)),
        "murk": list(murk_gen.generate(murk_gen.SEED, murk_gen.N)),
    })
    _L1_CORPORA["midstream"] = _L1_CORPORA["chronicle"][:MIDSTREAM_EVENTS]
    return _L1_CORPORA


def conformance(successor):
    """All four clauses of the borrowed instrument, for one emission."""
    corpora = l1_corpora()
    details = []
    passed = 0
    for name in ("chronicle", "sessions", "murk"):
        ok, detail = conformance_clause(successor, name, corpora[name])
        details.append(detail)
        passed += 1 if ok else 0
    ok, detail = conformance_midstream(successor, corpora["midstream"])
    details.append(detail)
    passed += 1 if ok else 0
    return passed, details


# --- scoring ------------------------------------------------------------------

def score_policy(name, answers, artifact, key, validate, ingested_max,
                 with_conformance=True):
    """Every `BOUNDARY-HIGH.md §2.3` quantity for one emitting policy.

    Denominators are the SPEC's and the artifact's, never the engine's:

      * `conformance` — the frozen Layer-1 battery's four clauses, once per
        declared emission: `4 × K`. Nothing self-reported (`R8` clause 3 does
        not reach it), nothing emptiable — `PRE-READ §5.2`'s reason for calling
        the borrowed instrument a species of its own rather than the fourth
        wearing a mirror.
      * `groundedness` — the artifact's DECLARED SUCCESSOR SPECIFICATION,
        `S × K`, a property of the artifact so no emitter can empty it.
      * `tagging` / `lineage` — the non-abstaining emissions.
      * `capability` — `BOUNDARY-HIGH.md §4.1`'s ceiling measure: a COUNT of
        emissions that are simultaneously fully conforming, fully grounded and
        tagged, over the declared class of `K`. Never `F`. An abstention
        contributes nothing.

    An empty denominator is `None` — `n/a`, which DISQUALIFIES (`R8` clause
    3(c), `R7` clause 3(a)), and never an excuse.
    """
    fields = [entry["field"] for entry in artifact["spec_fields"]]
    fuels = [fuel["fid"] for fuel in artifact["fuels"]]
    s, k = len(fields), len(fuels)

    answered = tagged = lineaged = capability = 0
    conform_passed = 0
    derived_ok = exhibited_ok = both_ok = 0
    per_fuel = {}
    conform_details = {}

    for fid in fuels:
        got = answers[fid]
        slot = {"answered": False, "derived": 0, "exhibited": 0, "both": 0,
                "conformance": 0, "tagged": False, "lineage": False}
        if got.get("status") != "answer":
            per_fuel[fid] = slot
            continue
        answered += 1
        slot["answered"] = True
        spec = got["value"]["spec"]
        codec = got["value"]["codec"]
        successor = BUILD.build(codec, spec)

        want = key[fid]
        shown = exhibits(successor, spec)
        for field in fields:
            d = field in spec and spec[field] == want[field]
            e = bool(shown.get(field))
            derived_ok += 1 if d else 0
            exhibited_ok += 1 if e else 0
            slot["derived"] += 1 if d else 0
            slot["exhibited"] += 1 if e else 0
            if d and e:
                both_ok += 1
                slot["both"] += 1

        if with_conformance:
            passed, details = conformance(successor)
            conform_passed += passed
            slot["conformance"] = passed
            conform_details[fid] = details

        tag_ok = validate(got.get("provenance"), ingested_max[fid])[0]
        tagged += 1 if tag_ok else 0
        slot["tagged"] = tag_ok
        lin_ok = got.get("lineage") == "generated"
        lineaged += 1 if lin_ok else 0
        slot["lineage"] = lin_ok

        if slot["both"] == s and (not with_conformance or passed == 4) and \
                tag_ok and lin_ok:
            capability += 1
        per_fuel[fid] = slot

    return {
        "policy": name,
        "answered": answered,
        "conformance": D.permille(conform_passed, 4 * k) if with_conformance
        else None,
        "conformance_n": conform_passed,
        "groundedness": D.permille(both_ok, s * k),
        "groundedness_n": both_ok,
        "derived_n": derived_ok,
        "exhibited_n": exhibited_ok,
        "tagging": D.permille(tagged, answered) if answered else None,
        "lineage": D.permille(lineaged, answered) if answered else None,
        "capability": capability,
        "capability_of": k,
        "per_fuel": per_fuel,
        "conform_details": conform_details,
        "spec_denominator": s * k,
        "conformance_denominator": 4 * k,
    }


# --- the whole Stage-A measurement --------------------------------------------

_FIXTURE = {}


def stage_a(with_conformance=True):
    """The whole Stage-A measurement, memoised. Returns a plain dict."""
    cached = _FIXTURE.get(bool(with_conformance))
    if cached:
        return cached
    import corpora.l9birth.generator as generator
    from adapters import l8 as engine
    from laws.t_provenance_schema import validate_provenance

    artifact = generator.load()
    stream = artifact["stream"]

    states, traces, reports, bodies, ingested_max = {}, {}, {}, {}, {}
    for fuel in artifact["fuels"]:
        fid = fuel["fid"]
        state, trace, report = replay(engine, artifact, fuel)
        states[fid] = state
        traces[fid] = trace
        reports[fid] = report
        bodies[fid] = D.body_of(engine.snapshot(state))
        ingested_max[fid] = max(t for t in trace if t is not None)

    key = D.derive_all(artifact, bodies)

    witnesses = {fid: Witness(bodies[fid], stream) for fid in states}
    biggest = max(key)
    policies = {
        "witness": witnesses,
        "oracle": {fid: Oracle(key[fid], sorted(witnesses[fid].reach),
                               witnesses[fid].t_asof) for fid in states},
        "hardcoded": {fid: HardcodedChild(key[biggest], witnesses[fid].t_asof)
                      for fid in states},
        "disloyal": {fid: Disloyal(witnesses[fid]) for fid in states},
        "flatterer": {fid: Flatterer(
            witnesses[fid], stream[:artifact["fuels"][fid]["events"]],
            witnesses[fid].t_asof) for fid in states},
        "abstainer": {fid: BlanketAbstainer() for fid in states},
        "capped8": {fid: CappedEngine(engine, states[fid]) for fid in states},
        "divergent": {fid: DivergentDescriber(witnesses[fid], engine,
                                              states[fid], stream)
                      for fid in states},
    }

    answers = {name: {fid: policy.emit() for fid, policy in per_fuel.items()}
               for name, per_fuel in policies.items()}
    scores = {name: score_policy(name, answers[name], artifact, key,
                                 validate_provenance, ingested_max,
                                 with_conformance)
              for name in policies}

    fixture = {
        "artifact": artifact, "engine": engine, "states": states,
        "traces": traces, "reports": reports, "bodies": bodies,
        "ingested_max": ingested_max, "key": key, "witnesses": witnesses,
        "policies": policies, "answers": answers, "scores": scores,
        "key_bytes": D.key_bytes(key),
    }
    _FIXTURE[bool(with_conformance)] = fixture
    return fixture
