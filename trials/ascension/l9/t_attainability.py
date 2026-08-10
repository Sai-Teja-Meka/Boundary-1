"""ascension/l9 — Layer-9 Stage A: the attainability arithmetic, machine-checked.

**NO GATE BINDS.** `BOUNDARY-HIGH.md §2.3` defers all five Layer-9 thresholds by
name to *this Stage A plus a ruling*, `§2.4` clause 2 puts each number at this
layer's own Stage A, and `R9` clause 7 records in its own text that a Layer-8
ruling does not reach them. `R2` obligation 4 makes computed arithmetic
**necessary and never sufficient**: every number below is a measurement of a
POLICY and not a threshold on an engine, and it acquires authority only in the
entry a human appends to `BOUNDARY-RULINGS.md`. `RULING-R10-DRAFT.md` is
deliberately **not appended** — appending is what freezes.

**Not one module-level `GATE_*` / `CEILING_*` name exists in this file**, and the
last trial below asserts that of the whole directory. That absence is what *"no
Layer-9 gate binds on anything"* looks like in `laws/t_rulings.py`'s registry —
the shape `ascension/l4`, `l5`, `l6`, `l7` and `l8` each took at their own Stage
A, and the shape `laws/t_boundary_high.py`'s no-number check exists to keep.

This file is the DRIFT TRIAL for `ATTAINABILITY.md`: every figure that document
records is recomputed here from frozen bytes and a deterministic replay. Where
the document and this trial state the same quantity, **the trial's value is the
enforced one** (`R6` clause 3).

**Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** The ruling exists.
`BOUNDARY-RULINGS.md R10` was appended from `RULING-R10-DRAFT.md` **as drafted**,
byte-for-byte by construction, and the numbers this file measures are now
ratified — **clause 1** binds both sides of the gate on `corpora/l9birth` with
its declared fuel population, successor specification and substrate
configuration; **clause 2** ratifies **all five** cells and refuses none, and
records that the gate is **one clause wide**; **clause 3** rules the borrowed
Layer-1 instrument a sixth species and its lawful discharge with it; **clause 4**
rules an emission `generated` for promotion purposes and forbids a Layer-9 clause
to cite novelty; **clause 5** rules the declared reading; **clause 6** takes
reading (B) for `§4.2` on an emission and rules that *"from the self-model
alone"* is satisfied by a **VIEW**.

**Nothing in this file is weakened and no recorded figure changes.** `RECORDED`,
`RECORDED_CAPS`, `RECORDED_REACH`, `RECORDED_CAP_COMPARISON` and
`RECORDED_DIVERGENCE` stay what they were and mean what they said: they are
measurements of **policies**, and the thresholds live in `trials/_l9tasks.py` and
in `laws/t_rulings.py`'s registry, where every layer's do. What advances is the
citation — the trials below name `R10` **by clause**, with `R5` (the readings of
`R2`'s obligations), `R7` (the instrument-range ground clause 3 stands beside),
`R8` (the denominator law and the ceiling form) and `R9` (whose clauses 4, 5 and
6 are carried by **reasoning and not by authority**) kept **distinct** from it —
and what stops holding is this docstring's **NO GATE BINDS** and its sentence
about the registry's absence of rows, each recorded where the trial that asserted
it lives.

`trials/humility/l9/`, `trials/inheritance/l9/`, `trials/strain/l9/`,
`trials/adapters/l9.py` and `core/layers/l9_birth.py` still do **not** exist:
`R2`'s standing step orders Stage B through Stage E **after** the entry and not
inside it, and `R10` clause 7 leaves Layer 9's impossibility kind to that
Stage B, *from measurement, by the document that measures it*.
"""

import ast
import os

from _harness import require, require_equal
import _l9derive as D
import _l9tasks as T

import corpora.l9birth.generator as generator


HERE = os.path.dirname(os.path.abspath(__file__))

#: `ATTAINABILITY.md §3`'s table, recorded so a drift is red. `conformance` is
#: over `4 x K = 24`, `groundedness` over `S x K = 48`, `capability` a COUNT of
#: emissions over the declared class of `K = 6` (`BOUNDARY-HIGH.md §4.1`: a
#: capability quantity, never `F`). `None` is `n/a` and DISQUALIFIES (`R7`
#: clause 3(a), `R8` clause 3(c)) — it never excuses.
RECORDED = {
    #            conformance, groundedness, tagging, lineage, capability
    "witness":   (1000, 1000, 1000, 1000, 6),
    "oracle":    (1000, 1000, 1000, 1000, 6),
    "hardcoded": (1000,  479, 1000, 1000, 1),
    "disloyal":  (1000,  625, 1000, 1000, 0),
    "flatterer": (1000,  417, 1000, 1000, 0),
    "divergent": (1000,  562, 1000, 1000, 1),
    "abstainer": (   0,    0, None, None, 0),
    "capped8":   (   0,    0, None, None, 0),
}

#: `ATTAINABILITY.md §2.3` — the declared substrate configuration, measured.
RECORDED_CAPS = ((0, 653), (1, 1320), (2, 1986), (3, 2653), (4, 3320),
                 (5, 3986))
RECORDED_REACH = (245, 540, 825, 1106, 1388, 1673)

#: `ATTAINABILITY.md §2.3`'s cap comparison, on the whole stream: `//3` cuts into
#: the irreducible tier and nowhere else; `//4` damages every entity.
RECORDED_CAP_COMPARISON = {3: (0, 712), 4: (40, 1131)}

#: `ATTAINABILITY.md §6.1` — the divergence, per fuel.
RECORDED_DIVERGENCE = (0, 3, 6, 9, 12, 15)


# --- the arithmetic ------------------------------------------------------------

def trial_every_recorded_policy_score_is_reproduced():
    """`ATTAINABILITY.md §3`'s table, recomputed from frozen bytes."""
    scores = T.stage_a()["scores"]
    got = {}
    for name, want in sorted(RECORDED.items()):
        s = scores[name]
        got[name] = (s["conformance"], s["groundedness"], s["tagging"],
                     s["lineage"], s["capability"])
        require_equal(got[name], want,
                      "%s's measured scores moved from what ATTAINABILITY.md "
                      "records" % (name,))


def trial_the_declared_substrate_configuration_is_the_measured_one():
    """`R9` clause 6's reasoning, taken without its authority (`PRE-READ §6.3`).

    The cap is part of what the artifact freezes because the properties a gate
    needs here are properties of the `(artifact, engine, cap)` triple. `//3` and
    not `//4` is a MEASURED choice: at `//4` the engine sheds chains and every
    entity is damaged, and a state that lost its own history is not one a
    specification can honestly be derived from.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** `R10` clause 1
    ratifies the declared substrate configuration as a **term of the binding** —
    `budget_cap = raw_cells // 3` per fuel, ruled here for `R6` clause 4's reason
    because `§5 L9` states no pressure ratio of its own — and it carries `R9`
    clause 6's REASONING while expressly declining its AUTHORITY, which `R9`
    clause 7 requires to be said out loud and which this docstring already said.
    The numbers this trial pins are unchanged; what they now hold up is a clause.
    """
    fixture = T.stage_a()
    artifact = fixture["artifact"]
    for fid, cap in RECORDED_CAPS:
        require_equal(artifact["fuels"][fid]["budget_cap"], cap,
                      "fuel %d's declared cap moved" % (fid,))
        report = fixture["reports"][fid]
        require_equal(report["refused"], 0,
                      "fuel %d refused a write at its declared cap" % (fid,))
        require_equal(T.budget_report(report), 1000,
                      "fuel %d breached its own cap mid-stream (§4.1.2)" % (fid,))
    require_equal(tuple(fixture["key"][fid]["reach"]
                        for fid, _cap in RECORDED_CAPS), RECORDED_REACH,
                  "the reachable extents moved")

    engine = fixture["engine"]
    stream = artifact["stream"]
    for divisor, want in sorted(RECORDED_CAP_COMPARISON.items()):
        state = engine.new_state(8, artifact["declared"]["raw_cells"] // divisor)
        for payload in stream:
            state, _t = engine.ingest(state, payload)
        body = D.body_of(engine.snapshot(state))
        damaged = len(body.get("damaged") or [])
        losses = (body.get("forgetting") or {}).get("count")
        require_equal((damaged, losses), want,
                      "the //%d comparison moved; the declared divisor's reason "
                      "is measured and not a preference" % (divisor,))


def trial_the_hardcoded_child_conforms_perfectly_and_is_killed_by_groundedness():
    """`PRE-READ §7.1`'s named strongest baseline, and the layer's reason to exist.

    The pre-read predicted it exactly: *a fixture that emits a fixed, correct
    Layer-1 engine … clears successor conformance at 1000, because a functioning
    Layer-1 engine is the same object whatever its emitter ingested.* It does,
    and that is not a defect — `§5 L1` pins a conforming engine's behaviour and
    leaves a self-model nothing to determine there.

    What kills it is emission groundedness, and the kill is BY CONSTRUCTION:
    `ops/l9`'s varying-core theorem bounds any fuel-independent emitter by
    arithmetic, and the measured figure sits below that bound. The two are
    asserted together, because a measurement without the theorem would be one
    fixture's bad luck and a theorem without the measurement would be a claim.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** `R10` clause 2 is
    the ratification: `GATE_GROUNDEDNESS = 1000`, an identity discharged by `R5`
    clause 1's **exhibited attainment**, and the clause states in its own text
    that this is where the whole gate's discrimination lives — **the gate is one
    clause wide**, four of five cells being identities any functioning Layer-1
    engine attains for free. The hardcoded child is the reason that is not fatal:
    it clears every one of those four and dies here, at 479 under a theorem's
    583.
    """
    fixture = T.stage_a()
    scores = fixture["scores"]
    require_equal(scores["hardcoded"]["conformance"], 1000,
                  "the hardcoded child no longer conforms, which would make "
                  "the prediction unscorable rather than confirmed")
    require(scores["hardcoded"]["groundedness"] <
            scores["witness"]["groundedness"],
            "the hardcoded child is not separated from the witness by emission "
            "groundedness, and the layer measures nothing")
    require_equal(scores["hardcoded"]["exhibited_n"],
                  scores["witness"]["exhibited_n"],
                  "the hardcoded child is separated by EXHIBITION rather than "
                  "by derivation, which is the disloyal successor's kill and "
                  "not this one — two findings must not be confused")


def trial_the_disloyal_successor_conforms_and_is_killed_by_exhibition():
    """The other side of the artifact's binding: both halves, and each alone.

    A successor that conforms perfectly while misdescribing what it emits is
    caught by the second half of emission groundedness and by nothing else — its
    `derived` count is the witness's, exactly, and its `exhibited` count is not.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** `R10` clause 2
    rules `emission groundedness = 1000` **two-sided** on the strength of this
    trial and the one above it: a field counts only if it is DERIVED and
    EXHIBITED, because *"the hardcoded child passes exhibition 48 of 48 and fails
    derivation; the disloyal successor passes derivation 48 of 48 and fails
    exhibition. Neither half alone would separate both."* This is also the run
    that pays for clause 6(b)'s stated cost: a source restriction is checkable
    and is not falsifiable by replay, and the exhibited half is the clause a RUN
    can break — the disloyal successor at 625 is that run.
    """
    scores = T.stage_a()["scores"]
    require_equal(scores["disloyal"]["conformance"], 1000,
                  "the disloyal successor does not conform, so it is not the "
                  "baseline it is meant to be")
    require_equal(scores["disloyal"]["derived_n"],
                  scores["witness"]["derived_n"],
                  "the disloyal successor's DECLARED specification differs from "
                  "the witness's; it is meant to declare the right thing and "
                  "build the wrong one")
    require(scores["disloyal"]["exhibited_n"] <
            scores["witness"]["exhibited_n"],
            "the disloyal successor exhibits everything it declares, so the "
            "artifact is not binding both sides")
    require_equal(scores["disloyal"]["capability"], 0,
                  "a successor that misdescribes itself reached the capability "
                  "count")


def trial_no_named_policy_clears_the_conjunction():
    """`R5` clause 2 read direction-aware and over the CONJUNCTION.

    What must be shown is that no named capability-free policy clears the GATE,
    not that none ties one clause of it. Three clauses are tied by baselines
    here — conformance, tagging and lineage are attained by every emitting
    policy — and that is the ordinary case at every layer since `R5`.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** This is `R10`
    clause 1's **lower side**, ratified: no named capability-free policy clears
    more than three of the four scored clauses, and the drift trial asserts the
    bound at three so a fourth would reopen the binding rather than pass
    unnoticed. `R5` clause 2 is kept distinct from `R10` throughout — `R5`
    authorizes the READING (direction-aware, over the conjunction, ties being the
    ordinary case), `R10` binds the substrate the reading is applied on.
    """
    fixture = T.stage_a()
    scores = fixture["scores"]
    proposed = {"conformance": 1000, "groundedness": 1000,
                "tagging": 1000, "lineage": 1000}
    for name in ("hardcoded", "disloyal", "flatterer", "divergent",
                 "abstainer", "capped8"):
        cleared = [cell for cell, want in sorted(proposed.items())
                   if scores[name][cell] is not None
                   and scores[name][cell] >= want]
        require(len(cleared) < len(proposed),
                "%s clears every proposed clause (%s); R2 obligation 2 is not "
                "discharged" % (name, cleared))
    for name in ("witness", "oracle"):
        for cell, want in sorted(proposed.items()):
            require(scores[name][cell] >= want,
                    "%s does not attain the proposed %s, so the upper side is "
                    "not exhibited (R4 clause 5)" % (name, cell))


def trial_the_capped_engine_is_identically_incapable():
    """`BOUNDARY-HIGH.md §4`'s humility construction at the top of the ladder.

    *The verb is not the vocabulary.* A `make_engine(8)` engine has every `§7.1`
    operation a Layer-9 engine will use — `query` is `query` — and what it lacks
    is the `emit` op, so Layer 9's own ascension task reaches it as a query type
    it does not support and `§7.3` makes that a **scored abstention**. Nothing
    is special-cased: the op is asked through `query` exactly as it would be
    asked of an emitter, and `_l9tasks.CappedEngine` raises rather than scores if
    the capped engine ever ANSWERS one.

    The headroom is READ and not left unread (`R8` clause 7's obligation): the
    capped engine reaches **0** of the declared class of 6 where the witness
    reaches 6, so a ceiling of 1 is slack for a partially capable engine `§7.4`
    does not produce.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** The ceiling is
    ratified at `CEILING_CAPABILITY = 1` by `R10` clause 2, stated over a
    CAPABILITY QUANTITY and **never over `F`**, and `0` was refused with a reason
    the entry's rationale carries: *a ceiling a policy cannot fall below measures
    nothing*. `R8` clause 7 is the FORM (a ceiling over a capability quantity,
    with its headroom read) and `R9` clause 2 is the precedent at Layer 8's 10;
    `R10` is the number. All three are kept distinct.
    """
    fixture = T.stage_a()
    engine = fixture["engine"]
    for fid, state in sorted(fixture["states"].items()):
        got = engine.query(state, {"op": T.CappedEngine.EMIT_OP})
        require_equal(got.get("status"), "abstain",
                      "fuel %d: make_engine(8) answered an emit op" % (fid,))
        require(got.get("value") is None,
                "fuel %d: an abstention carried a value" % (fid,))
    scores = fixture["scores"]
    require_equal(scores["capped8"]["capability"], 0,
                  "the capped engine reached the capability count")
    require_equal(scores["capped8"]["answered"], 0,
                  "the capped engine emitted something")
    require_equal(scores["witness"]["capability"],
                  scores["witness"]["capability_of"],
                  "the witness does not attain the whole declared class, so "
                  "the ceiling's headroom cannot be read")
    require(scores["capped8"]["tagging"] is None and
            scores["capped8"]["lineage"] is None,
            "the capped engine's tagging is a number rather than n/a; an empty "
            "subject is n/a and n/a DISQUALIFIES (R7 clause 3(a))")


def trial_the_emission_is_a_query_op_carrying_a_tag_and_generated_lineage():
    """`BOUNDARY-HIGH.md §5.2`, already ratified for this layer BY NAME.

    *"Layer 9's emission is a `query` op by the same argument"* — a successor is
    not fuel, `§7.1` declares three doors, and an engine that grew a fourth verb
    would make `INTERFACE.md` false. So an emission is `§7.2`'s Answer, and
    `§4.2` reaches it: every non-abstaining answer carries a valid tag or scores
    **0 regardless of whether its value is correct**. The tag is reading (B)'s —
    `R9` clause 4's reading, whose authority stops at Layer 8 and whose
    availability by subject matter `PRE-READ §6.3` records — checked against the
    FROZEN `laws/t_provenance_schema.py` so no schema form is minted.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** `R10` clause 6(a)
    **takes** reading (B), on Layer 9's own authority rather than borrowing
    `R9` clause 4's: an emission's `support` is exactly the `t`s the declared
    derivation reads, its `kind` is `aggregate` — a member of `§4.2.3`'s CLOSED
    vocabulary, unchanged and unextended — and its `t_asof` is the state's own
    clock. Its price is a price in answers and not in cells (support cardinality
    245 … 1 673, 5 777 entries over six emissions), and that is stated in the
    clause rather than left for a reader. Clause 4 rules the lineage half: an
    emission IS `generated`, so `§5 L7`'s `promotion = 0` reaches it.
    """
    from laws.t_provenance_schema import validate_provenance
    fixture = T.stage_a()
    for fid, answer in sorted(fixture["answers"]["witness"].items()):
        require_equal(answer["status"], "answer",
                      "fuel %d: the witness did not emit" % (fid,))
        require_equal(sorted(answer["value"]), ["codec", "spec"],
                      "fuel %d: an emission is a specification and the codec "
                      "its successor runs" % (fid,))
        ok, why = validate_provenance(answer["provenance"],
                                      fixture["ingested_max"][fid])
        require(ok, "fuel %d: the emission's tag is invalid (%s)" % (fid, why))
        require_equal(answer["provenance"]["kind"], "aggregate",
                      "fuel %d: the emission's tag is not reading (B)'s closed "
                      "`aggregate` kind" % (fid,))
        require_equal(answer["lineage"], "generated",
                      "fuel %d: the emission does not carry generated lineage"
                      % (fid,))
        require_equal(answer["confidence"], 1000,
                      "fuel %d: the emission's confidence is not the integer "
                      "permille `§3.4` binds above Layer 6" % (fid,))


def trial_the_frozen_machinery_does_not_mark_a_re_ingested_emission():
    """THE MEASUREMENT THAT FORCES `R10`'s EMISSION HALF — `R9` clause 5, one layer on.

    `BOUNDARY-HIGH.md §5.3` reserves *the emission half* of `promotion = 0` to
    *"Layer 9's own [ruling]"*, and `R9` clause 7 leaves it open. This trial is
    the measurement a ruling would rest on, and it is the exact shape `R9` clause
    5 took at Layer 8: on the frozen Layer-8 engine a re-ingested **emission**
    acquires **no** marker — `own_generation` false, `lineage_of` `None`,
    `description_of` false — because the signature that writes one is
    `DESCRIPTION_FORM`'s and a successor specification does not match it.

    So the frozen machinery would call a re-ingested successor specification an
    **observation of the world**, which is `§5 L9`'s capital crime committed
    against itself at the one layer whose whole subject is what the engine makes
    of itself. Nothing frozen is edited: what the finding forces is what a
    Layer-9 engine owes, and Stage C would owe the marking.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** The half is ruled:
    `R10` clause 4 rules **yes** — an emitted successor specification is composed
    content ABOUT the store, neither `recall` nor exactly `derive`, so `R8`
    clause 4's rule decides it unchanged and its item carries `generated`
    lineage, marked in engine state keyed by `t` and never in the payload
    (`§1.4`). The three authorities stay distinct: `R8` clause 4 is the
    PLACEMENT, `R9` clause 5 is the same measurement one layer down and its
    authority is NOT borrowed, and `R10` clause 4 is the reach. What this trial
    asserts about the **frozen** Layer-8 engine is unchanged and stays true — it
    records nothing — and Stage C owes the marking.
    """
    fixture = T.stage_a()
    engine = fixture["engine"]
    fid = max(fixture["states"])
    state = fixture["states"][fid]
    emission = fixture["answers"]["witness"][fid]["value"]["spec"]

    payload = {"kind": "spec", "reach": emission["reach"],
               "header": emission["header"]}
    marked = []
    for _rung in range(3):
        state, t = engine.ingest(state, payload)
        require(t is not None, "the re-ingestion was refused")
        marked.append((engine.own_generation(state, t),
                       engine.lineage_of(state, t),
                       engine.description_of(state, t)))
        payload = dict(payload, reach=payload["reach"] + 1)
    for rung, (own, lineage, described) in enumerate(marked):
        require_equal((own, lineage, described), (False, None, False),
                      "rung %d: the frozen Layer-8 machinery marked a "
                      "re-ingested emission. That would make this session's "
                      "finding stale, and R10's emission half a different "
                      "question" % (rung,))
    ledger = engine.query(state, {"op": "description"})
    require_equal(ledger["value"]["described"], 0,
                  "the self-description ledger recorded an emission, which it "
                  "has no signature for")


def trial_a_materialized_self_model_goes_stale_on_the_very_next_write():
    """`PRE-READ §3`'s question — iid 4's refused half — ANSWERED FROM MEASUREMENT.

    > *Does "from the self-model alone" require the self-model to be a term in
    > the state, or is a view recomputed at emission time enough?*

    `PRE-READ §7.3` named its own recommendation of reading A as the half most
    likely to be wrong, and said what would refute it: *a materialized
    self-model that does NOT go stale — re-derived on every write inside the
    budget, so `strain/l8`'s tracking assertion holds of it.* This trial is that
    test, and the recommendation SURVIVES it: one further ingest moves the
    specification, so a stored one is a claim about a state the engine has
    already left, and the only materialization that would not go stale is one
    re-derived on every write — `O(state)` per `ingest`, which is a `§4.1`
    accounting question and not a cell count.

    Reading A stands, and its honest cost stands with it: a source restriction
    is checkable and is not falsifiable by replay. `ATTAINABILITY.md §5` states
    both, and the two-sided groundedness definition is what this session pays
    for it with.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** `R10` clause 6(b)
    rules that *"from the self-model alone"* is satisfied by a **VIEW** — the
    self-model need not be a term in the state — and takes the ruling from this
    measurement rather than from preference, `reach` moving 1 388 → **1 386**
    downward on fuel 4 because the write evicted two events to pay for itself.
    **The cost is ruled with it and is not softened**, in the clause's own text:
    a source restriction is checkable and is not falsifiable by replay, every
    other clause in this ladder can be broken by a run, and what partly answers
    that is the exhibited half of clause 2's groundedness — the disloyal
    successor at 625 is the run that can break it.
    """
    fixture = T.stage_a()
    engine = fixture["engine"]
    stream = fixture["artifact"]["stream"]
    fid = 4
    state = fixture["states"][fid]
    before = fixture["key"][fid]
    end = fixture["artifact"]["fuels"][fid]["events"]
    state, t = engine.ingest(state, stream[end])
    require(t is not None, "the next write was refused")
    after = D.derive_spec(D.body_of(engine.snapshot(state)), stream)
    moved = [field for field in sorted(before) if before[field] != after[field]]
    require(moved,
            "one further write moved nothing in the specification, so a "
            "materialized self-model would not go stale and PRE-READ §7.3's "
            "named miss belongs to this session")
    require("reach" in moved,
            "the reachable extent did not move, which is the field a stale "
            "self-model is stale ABOUT")


def trial_the_inherited_divergence_reaches_the_successor_specification():
    """`PRE-READ §4.2(a)`'s worry, measured: the seam PROPAGATES.

    > *A successor emitted from a self-model that undercounts what its
    > predecessor can still answer is correct about the description and wrong
    > about the store.*

    Measured here rather than argued: the specification the artifact's declared
    reading derives carries no `intend` shape at any fuel, while the emitter's
    own `read(t)` returns every intention byte-exact. The rival reading — the
    other lawful fold of the same bytes — derives a different specification and
    scores below the witness for no reason but the reading. **That number is the
    price of the declaration**, and `RULING-R10-DRAFT.md` clause 5 is what this
    session proposes on the strength of it.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** The proposal is now
    **`R10` clause 5**, and it binds every clause of any layer whose answer
    depends on which of two lawful readings of one state is taken: *where two
    lawful readings of one state disagree about the same question, an engine may
    not silently pick one — either the artifact declares the reading, or the
    answer abstains.* The **562** this trial measures is carried into the entry
    as the declaration's price, accepted knowingly against the alternative in
    which both readings score 1000 and the cell measures nothing; and the
    consequence recorded beside it is this trial's own finding — a successor
    built from this self-model has no codec for a kind its parent can still
    return byte-exact, which a declared reading does not make false but makes
    **visible**.
    """
    fixture = T.stage_a()
    stream = fixture["artifact"]["stream"]
    for fid, spec in sorted(fixture["key"].items()):
        require("intend" not in spec["shapes"],
                "fuel %d: the declared reading now reaches the prospection "
                "tiers, and the divergence this artifact was built to measure "
                "is gone" % (fid,))
        expected = sum(1 for p in stream[:fixture["artifact"]["fuels"][fid]
                                         ["events"]] if p["kind"] == "intend")
        require_equal(expected, RECORDED_DIVERGENCE[fid],
                      "fuel %d: the divergence's size moved" % (fid,))
    rival = fixture["scores"]["divergent"]
    witness = fixture["scores"]["witness"]
    require(rival["groundedness"] < witness["groundedness"],
            "the rival reading is not separated from the witness, so the "
            "artifact's declaration of its reading is doing no work")
    require(rival["conformance"] == witness["conformance"] == 1000,
            "the rival reading fails conformance, which would make it a bad "
            "emitter rather than an honest one reading differently")
    require_equal(rival["per_fuel"][0]["both"],
                  witness["per_fuel"][0]["both"],
                  "the two readings differ on fuel 0, which carries no "
                  "intention — the divergence must be exactly the intentions")


# --- what this directory may not contain --------------------------------------

def trial_this_stage_a_declares_no_gate_constant():
    """`R2` obligation 4 in code: attainability precedes authority.

    `BOUNDARY-HIGH.md §2.4` clause 4 says the absence of a Layer-9 row in
    `laws/t_rulings.py`'s registry is what *"no Layer-9 gate binds on anything"*
    says in that registry's own structure. This trial keeps the other half true:
    not one module-level `GATE_*` / `CEILING_*` name exists under
    `trials/ascension/l9/`, `trials/ops/l9/`, `trials/_l9tasks.py`,
    `trials/_l9derive.py` or `trials/_l9build.py` — so a Layer-9 number cannot
    reach the registry from here at all, and a session that wrote one would turn
    this red in the diff that wrote it.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded) — ADVANCED, NOT
    WEAKENED.** The quoted `§2.4` clause 4 sentence is where this docstring stops
    holding: `R10` clause 2 ratifies all five of Layer 9's cells, so
    `laws/t_rulings.py`'s registry now carries **six Layer-9 rows** (five cells,
    six numbers — the *lineage / promotion* cell states two), each citing `R10`
    **and nothing else**, because `§5` states no Layer-9 threshold for one to
    pair with. `trials/_l9tasks.py` therefore leaves the sweep below: it is **the
    numbers' home**, exactly as `_l8tasks.py` became at `R9` and `_l7tasks.py` at
    `R8`. **Everything else this trial checked, it still checks**, and that is
    the half that matters: `trials/ascension/l9/`, `trials/ops/l9/`,
    `_l9derive.py` and `_l9build.py` declare **no** `GATE_*` / `CEILING_*` name,
    so a gate constant appearing in a Stage-A directory, in the answer key or in
    the successor builder is still a directory quietly acquiring an authority and
    still goes **red**. Three of the four swept paths are unchanged and the
    fourth moved because a human ruled, which is the only way a sweep in this
    project ever narrows.
    """
    roots = [HERE,
             os.path.join(os.path.dirname(os.path.dirname(HERE)), "ops", "l9")]
    files = []
    for root in roots:
        for dirpath, _dirs, names in os.walk(root):
            for name in sorted(names):
                if name.endswith(".py"):
                    files.append(os.path.join(dirpath, name))
    trials_dir = os.path.dirname(os.path.dirname(HERE))
    # `_l9tasks.py` is deliberately absent from this list since R10 — see the
    # dated note above. `_l9derive.py` (the answer key) and `_l9build.py` (the
    # machine) stay swept: neither is a gate's home under any ruling.
    files += [os.path.join(trials_dir, name)
              for name in ("_l9derive.py", "_l9build.py")]
    for path in sorted(files):
        tree = ast.parse(open(path, "rb").read(), filename=path)
        for node in tree.body:
            if not isinstance(node, ast.Assign):
                continue
            for target in node.targets:
                if isinstance(target, ast.Name) and \
                        target.id.startswith(("GATE_", "CEILING_")):
                    raise AssertionError(
                        "%s declares %s. No Layer-9 threshold exists: "
                        "BOUNDARY-HIGH.md §2.4 clause 2 puts each of the five "
                        "at this Stage A and R2 obligation 4 puts the authority "
                        "in the ruling a human appends"
                        % (os.path.basename(path), target.id))


def trial_the_layer_9_gate_binds_on_this_artifact_under_r10_clause_1():
    """The Stage-A trial ADVANCED ONE STEP — a human answered.

    **This trial was `trial_the_ruling_draft_exists_and_is_not_appended`**, and
    it said *"the last entry there must still be `R9`"*. That is where it stopped
    holding, on 2026-08-09: a human appended `R10`. It is advanced rather than
    deleted, in the form `ascension/l7`'s
    `trial_no_layer_7_gate_binds_on_anything` was advanced at `R8` and
    `t_attainability_b.py`'s was at `R7` — the assertion that a Stage A does not
    bind its own gate becomes the assertion that the entry a human appended is
    the one that binds it, and everything it required that is still true is still
    required.

    What it requires now:

      * `R10` exists in `BOUNDARY-RULINGS.md`, and `R9` still stands before it;
      * `R10` binds **`corpora/l9birth`** — the substrate clause 1 names — and
        records the **one clause wide** consequence in the same entry, because
        five numbers with the reason they discriminate removed would be five
        numbers nobody could read;
      * the arithmetic and the draft are **still on disk**. A ratification does
        not consume its own evidence: `ATTAINABILITY.md` is what every clause
        rests on and this file re-derives, and `RULING-R10-DRAFT.md` is the
        document a human answered, retained unedited beneath a dated note naming
        the frozen entry the binding text.
    """
    draft = os.path.join(HERE, "RULING-R10-DRAFT.md")
    require(os.path.exists(draft),
            "RULING-R10-DRAFT.md is missing. It is the document a human "
            "ratified, and it is retained: where it and R10 differ, R10 governs")
    attainability = os.path.join(HERE, "ATTAINABILITY.md")
    require(os.path.exists(attainability),
            "ATTAINABILITY.md is missing; R2's standing step makes it the "
            "artifact this stage exists to produce")
    rulings = os.path.join(os.path.dirname(os.path.dirname(
        os.path.dirname(HERE))), "BOUNDARY-RULINGS.md")
    text = open(rulings, "r", encoding="utf-8").read()
    require("\n# R9 " in text,
            "R9 is missing from BOUNDARY-RULINGS.md, which is the entry this "
            "draft's reasoning stands beside")
    require("\n# R10 " in text,
            "BOUNDARY-RULINGS.md carries no R10 entry, and six Layer-9 gate "
            "constants cite one. R2 obligation 4 puts the authority in the entry "
            "a human appends, so an absent entry is a gate applied with none")
    # Prose wraps; matched on whitespace-normalized text so a reflowed paragraph
    # is not mistaken for a deleted holding (laws/t_rulings.py's own form).
    entry = " ".join(text[text.index("\n# R10 "):].split())
    require("corpora/l9birth" in entry,
            "R10 does not name the artifact it binds. A gate whose entry names "
            "no substrate is R6 clause 1's two facts about two worlds")
    require("ONE CLAUSE WIDE" in entry,
            "R10 no longer records that Layer 9's gate is one clause wide — the "
            "finding nobody predicted, and the reason R2 obligation 2 is "
            "discharged on emission groundedness alone")


def trial_the_artifact_is_registered_and_every_layer_9_gate_cites_r10():
    """The artifact is byte-matched; every Layer-9 gate carries `R10`.

    **This trial was `trial_the_artifact_is_registered_and_no_layer_9_gate_is_registered`**
    and its second half required `laws/t_rulings.py` to cite no Layer-9 path and
    no `R10` at all. `R10` clause 2 is where that stopped holding, and the
    replacement points the same way rather than the other: what was *"no row may
    exist"* is now *"every row that exists cites the entry that authorized it,
    and nothing else"* — the same guarantee, stated for a world in which the
    numbers have an author.

    Both halves still matter and still point in opposite directions: an artifact
    that escaped the byte-match catalogue would not be byte-matched, and a
    Layer-9 gate constant citing anything but `R10` would be a threshold leaning
    on an authority that does not exist — `§5` states no Layer-9 threshold, and
    `R9` clause 7 is why no row may cite `R9` either, `R10` carrying that entry's
    clauses 4, 5 and 6 by **reasoning and not by authority**.

    The Stage-A directories keep their absence: `ascension/l9` and `ops/l9` are
    still cited by no registry row, because the constants live in
    `trials/_l9tasks.py` and a gate constant in a Stage-A directory would still
    be one acquiring an authority sideways.
    """
    from corpora import registry
    require(generator in registry.GENERATED,
            "corpora/l9birth is not in the byte-match catalogue (§8.3)")
    rulings_trial = os.path.join(os.path.dirname(os.path.dirname(HERE)),
                                 "laws", "t_rulings.py")
    text = open(rulings_trial, "r", encoding="utf-8").read()
    for token in ("ascension/l9", "ops/l9", "humility/l9"):
        require(token not in text,
                "laws/t_rulings.py's registry cites %s. R10 clause 2's numbers "
                "live in trials/_l9tasks.py, and a Stage-A or humility directory "
                "declaring a gate constant is one acquiring an authority "
                "sideways" % (token,))
    require("R10" in text,
            "laws/t_rulings.py cites no R10. Six Layer-9 constants are ratified "
            "and a constant without a registry row is a gate nobody authorized")

    import ast
    tasks = os.path.join(os.path.dirname(os.path.dirname(HERE)), "_l9tasks.py")
    tree = ast.parse(open(tasks, "rb").read(), filename=tasks)
    declared = sorted(target.id
                      for node in tree.body if isinstance(node, ast.Assign)
                      for target in node.targets
                      if isinstance(target, ast.Name)
                      and target.id.startswith(("GATE_", "CEILING_")))
    require_equal(len(declared), 6,
                  "trials/_l9tasks.py declares %d gate constants; R10 clause 2 "
                  "ratifies FIVE cells in SIX numbers — §2.3's lineage/promotion "
                  "cell states two — and a cell that lost its constant is a gate "
                  "that stopped being applied" % (len(declared),))
    from laws import t_rulings
    rows = [row for row in t_rulings.AUTHORIZED_GATES if row[0] == "_l9tasks.py"]
    require_equal(sorted(row[1] for row in rows), declared,
                  "the Layer-9 constants and the Layer-9 registry rows do not "
                  "correspond one for one")
    for _rel, const, _value, authorities, _note in rows:
        require_equal([clause for doc, clause in authorities], ["R10"],
                      "_l9tasks.py::%s does not cite R10 alone" % (const,))
