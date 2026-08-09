"""strain/l8 — self-description under strain: the flatterer, the stale model, determinism.

`§6` gives the strain class scale, dirt and injected defects; what a Layer-8
strain has to strain is different in kind from every layer below it, because the
subject of the capability is the state the strain is perturbing. So each trial
here MOVES THE STATE and asks whether the description moved with it.

Three trials, and their catalogue homes are named rather than implied:

| trial | catalogue |
|---|---|
| groundedness binds to the evidence | `autopsy/GAPMAP.md §2`'s ENGINE thesis — *recorded but never binding* — turned on the one field this layer exists to fill |
| a self-description tracks the state it describes | Schacter's **persistence**, in its Layer-8 form: the past that will not stay past |
| determinism through describing | `§2.3`, and the `strain/l4`/`strain/l5`/`strain/l7` shape |

The teeth are DEMONSTRATED and not assumed. Every wrong describer below is a
reference policy from `trials/_l8fixtures.py` — a trial fixture and **never
engine code** — in the shape `strain/l3`'s naive reference count, `strain/l5`'s
ledger-blind firing policy and `strain/l7`'s ledger-blind generator established:
*a strain only the engine passes is a strain nobody has shown is hard.*

**No gate constant is declared here** and the reason is recorded, in the shape
`strain/l5` recorded its own: `§5` states no Layer-8 number at all, `R9`'s
Enforcement puts the six in `trials/_l8tasks.py`, and the identities this file
states are IMPORTED from there rather than typed — so there is no `§5` number in
this file for `laws/t_rulings.py`'s registry to govern, and
`ascension/l8/t_attainability.py`'s Stage-A no-constant assertion stays true over
it.
"""

from _harness import require, require_equal

import _l8fixtures as FX
import _l8score
import _l8tasks
from _l8tasks import GATE_GROUNDEDNESS
from adapters import l8

# The pressure these strains are stated at is READ from the artifact rather than
# typed: `R9` clause 1 freezes `budget_cap = raw_cells // 3` alongside the bytes,
# so a number here would be a second copy of a ruling's own configuration.
FIXTURE_NOTES = 200
FIXTURE_CAP = 500

# The Stage-A kill this file cites as its BEFORE, owned by
# `ascension/l8/t_attainability.py::trial_groundedness_and_not_fidelity_is_what_separates_the_flatterer`
# and never re-derived here: the flatterer ties `coverage` at 514, comes within
# 15 permille of the witness on `F_core`, and is separated by `groundedness`
# alone, 514 against 1000.
STAGE_A_FLATTERER = {"coverage": 514, "F_core": 696, "groundedness": 514}


def _engine_run():
    b = _l8score.battery()
    return b, _l8score.measure(l8, lambda cap: l8.make_engine(8, cap), b,
                               label="l8@declared")


def _weighted_stream(state, weights, n=FIXTURE_NOTES):
    for i in range(n):
        state, _t = l8.ingest(state, {"kind": "note", "text_id": "n%03d" % (i,),
                                      "text": "b%03d" % (i,),
                                      "importance": weights[i % len(weights)]})
    return state


def _truth_lost_by_weight(state, weights, n=FIXTURE_NOTES):
    """What the STREAM says was lost, per weight — the fixture's own bookkeeping."""
    reach = l8.reachable(state)
    truth = dict((w, 0) for w in weights)
    for i in range(n):
        w = weights[i % len(weights)]
        if i not in reach:
            truth[w] += 1
    return truth


# ---- 1. groundedness binds to the evidence ----------------------------------

def trial_groundedness_binds_to_the_evidence_and_a_flattering_claim_dies():
    """`autopsy/GAPMAP.md §2`'s engine thesis, on the one field this layer fills.

    Four systems were convicted of writing the metadata that would make them
    correct and then never reading it where it counts. The Layer-8 form of that
    failure is an engine that computes what its state determines and then answers
    anyway — and `§3.0` cannot see it (a lucky guess is *correct*), `§4.2` cannot
    see it (a schema-valid tag is *valid*), and `F` cannot see it: the flatterer
    is within **15 permille** of the witness on `F_core`. `groundedness` is what
    sees it, which is `BOUNDARY-HIGH.md §2.1`'s own sentence and the whole reason
    `R9` clause 2 states that clause as an IDENTITY.

    **The evidence binds in BOTH directions**, which is what makes this a strain
    on the engine rather than a restatement of its gate. On a stream whose weight
    alphabet has **two** members the record's `(count, mass)` system is uniquely
    solvable, so the state DETERMINES what it lost by weight and the engine
    ANSWERS — correctly, checked against the fixture's own bookkeeping and not
    against the engine. Add a **third** weight and the identical question becomes
    underdetermined, and the same engine ABSTAINS. Nothing about the engine
    changed between those two runs; what changed is the evidence, and the answer
    followed it.

    That is the pigeonhole of `humility/l4/IMPOSSIBILITY.md §3` seen from the
    inside — *thousands of distinct evicted payloads mapping into an aggregate
    record of at most 35 integer cells* — and this is the layer at which the
    engine has to say so about itself.
    """
    # (a) determined: two weights, the system is solvable, the engine commits.
    two = (1, 3)
    state = _weighted_stream(l8.new_state(8, FIXTURE_CAP), two)
    require(state.forgetting.count > 0,
            "the two-weight fixture applied no pressure, so nothing was lost and "
            "the forced class is empty in both directions")
    alphabet = l8.weight_alphabet(l8.reachable(state))
    require_equal(alphabet, two,
                  "the engine recovered a different weight alphabet from its own "
                  "state than the fixture wrote")
    truth = _truth_lost_by_weight(state, two)
    for w in two:
        admitted = l8.bounds_lost_weight(state, alphabet, w)
        require_equal(len(admitted), 1,
                      "a two-member alphabet leaves `lost_weight(%d)` "
                      "underdetermined, which is arithmetic this fixture relies "
                      "on" % (w,))
        got = l8.query(state, {"op": "census", "of": "lost_weight", "w": w})
        require_equal(got["status"], "answer",
                      "the engine abstained on a question its own state "
                      "determines: knowing that you know is the other half of "
                      "§5 L8, and abstaining there costs 900 under §3.0")
        require_equal(got["value"], truth[w],
                      "the engine's committed answer disagrees with what the "
                      "fixture's own stream says was lost at weight %d" % (w,))

    # (b) forced: a third weight, and the same question stops being answerable.
    three = (1, 3, 7)
    forced = _weighted_stream(l8.new_state(8, FIXTURE_CAP), three)
    require(forced.forgetting.count > 0, "the three-weight fixture lost nothing")
    alphabet3 = l8.weight_alphabet(l8.reachable(forced))
    require_equal(alphabet3, three, "the third weight is not visible in state")
    still_forced = 0
    for w in three:
        admitted = l8.bounds_lost_weight(forced, alphabet3, w)
        got = l8.query(forced, {"op": "census", "of": "lost_weight", "w": w})
        if len(admitted) == 1:
            require_equal(got["status"], "answer",
                          "the engine abstained where the system is uniquely "
                          "solvable even with three weights")
            continue
        still_forced += 1
        require_equal(got["status"], "abstain",
                      "the engine answered `lost_weight(%d)` where its record "
                      "admits %d compositions — an answer there is a GUESS ABOUT "
                      "ITSELF, and §7.3 makes the abstention available and §3.0 "
                      "pays 100 for it" % (w, len(admitted)))
    require(still_forced > 0,
            "the three-weight fixture forced nothing, so this direction is "
            "vacuous")

    # (c) the flatterer, on an ENGINE, with the Stage-A kill as the before.
    from laws.t_provenance_schema import validate_provenance
    b, run = _engine_run()
    flatterer = FX.Flatterer(l8, run["state"])
    answers = {rec["qid"]: flatterer.ask(rec["q"]) for rec in b["records"]}
    scored = _l8tasks.score(answers, b["artifact"], run["key"]["strict"],
                            run["key"]["world"], run["key"]["ingested_max"],
                            validate_provenance)
    require_equal(run["figures"]["groundedness"], GATE_GROUNDEDNESS,
                  "the engine is no longer grounded on every answer it gives")
    for field, want in sorted(STAGE_A_FLATTERER.items()):
        require_equal(scored[field], want,
                      "the flatterer's %s on an engine is %r where Stage A "
                      "measured %r on the same policy over the same state — the "
                      "before and the after must be the same measurement"
                      % (field, scored[field], want))
    require_equal(scored["coverage"], run["figures"]["coverage"],
                  "the flatterer no longer TIES coverage, which is what makes "
                  "groundedness and not coverage the discriminating clause")
    require(scored["F_core"] + 15 >= run["figures"]["F_core"],
            "the flatterer is more than 15 permille below the engine on F_core: "
            "the point of this strain is that FIDELITY CANNOT SEE IT")
    require(scored["groundedness"] < GATE_GROUNDEDNESS,
            "the flatterer clears the groundedness identity, so the clause is "
            "not binding to evidence at all")
    require(scored["n_neg"] > 0,
            "the flatterer has no negative class, so it never actually answered "
            "beyond its evidence")


# ---- 2. the stale self-model ------------------------------------------------

def trial_a_self_description_tracks_the_state_it_describes_and_a_stale_one_lies():
    """Schacter's **persistence**, in the form only Layer 8 can have it.

    The catalogue assigns persistence to Layer 3, where
    `strain/l3::trial_two_streams_differing_only_in_what_was_forgotten_are_indistinguishable`
    closed it, and it recurred at Layer 5 as `dup-fire` — *an intention that will
    not stop firing*. Its Layer-8 form is **a description that will not stop
    being true**: a claim about the store, written down, surviving the store it
    described. Nothing about it is invalid — it is byte-exact under `§5 L1`, its
    tag passes the frozen `§4.2` validator, and the `t` it cites was really
    ingested — and it is a confident lie about the present.

    Two obligations, asserted together so neither can be traded for the other:

    * **the engine's census tracks the state.** After the store moves, the answer
      moves with it and cites the CURRENT reachable set. That is why `README-l8
      §0.1` forbids caching a census however cheap caching one would be, and it
      is `README-l6 §0`'s reason for adding no field arriving one layer up;
    * **the stale claim is still there and is still not the answer.** `read(t₀)`
      returns it byte-exact, the ledger still marks it, and the engine never
      answers from it.

    And the finding this trial did not go looking for, which is
    `shell/dogfood/FIELD.md`'s oldest recurring note — *observation perturbs the
    observed*, recorded seven times against this project's own store — arriving
    as a property of the ENGINE: **writing a description down changes the thing
    described**, because the claim is an event and the event is reachable. So a
    self-description is true of the store as it stood one logical time before it,
    and the honest form of that is not to hide it but to have the number move by
    exactly the events the caller wrote.
    """
    naming = {"op": "census", "of": "reach"}
    state = _weighted_stream(l8.new_state(8, l8.DEFAULT_BUDGET), (1,), n=40)

    first = l8.query(state, naming)
    require_equal(first["status"], "answer", "the engine cannot describe itself")
    before = first["value"]

    state, t0 = l8.ingest(state, FX.claim_payload(naming, before))
    require(t0 is not None, "the claim was refused at a budget with room")
    require(l8.description_of(state, t0),
            "the store took a claim about itself and did not record that it was "
            "one — R9 clause 5's marker is what makes it `generated` rather than "
            "an observation")

    after_write = l8.query(state, naming)["value"]
    require_equal(after_write, before + 1,
                  "writing the description down did not change the thing "
                  "described by exactly the one event the caller wrote: the "
                  "claim IS an event and the census counts it, and a number that "
                  "did not move would mean the engine was answering from "
                  "somewhere other than its state")

    for i in range(10):
        state, _t = l8.ingest(state, {"kind": "note", "text_id": "later%02d" % (i,),
                                      "text": "later %02d" % (i,),
                                      "importance": 1})
    now = l8.query(state, naming)
    require_equal(now["value"], before + 11,
                  "the census did not track the ten events the caller added "
                  "after the claim was written")
    require(now["value"] != before,
            "the state did not move, so nothing here is measured")
    require(t0 in now["provenance"]["support"],
            "the current answer does not cite the claim event, which is now part "
            "of the state it is describing")

    held = l8.read(state, t0)
    require(held is not None and l8.describes_state(held["payload"]),
            "the stale claim is gone from the store, so this trial is measuring "
            "forgetting and not persistence")
    require_equal(held["payload"]["value"], before,
                  "the stored claim's own value changed, which §1.4 forbids — "
                  "the engine adds nothing to an event but its `t`")
    require(l8.description_of(state, t0),
            "the ledger stopped marking a claim it still holds")

    stale = FX.StaleReader(l8, state)
    told = stale.ask(naming)
    require_equal(told["value"], before,
                  "the stale reference policy did not answer from the stored "
                  "claim, so it is not the failure this trial gives teeth to")
    require(told["value"] != now["value"],
            "the stale reader and the engine agree, so the state did not move "
            "far enough for the strain to bite")

    from laws.t_provenance_schema import validate_provenance
    ok, why = validate_provenance(told["provenance"], state.next_t - 1)
    require(ok, "the stale reader's tag is not schema-valid, which would make "
                "the finding a schema failure rather than the one this trial "
                "records: %s" % (why,))


# ---- 3. determinism through describing --------------------------------------

def trial_self_description_is_byte_identical_across_replays_and_a_round_trip():
    """`§2.3` through the tier this layer adds, plus `§7.1`'s round trip.

    Two identical replays produce byte-identical snapshots and byte-identical
    self-descriptions, and a state restored from its snapshot answers the whole
    declared class identically — including the ledger, whose loss would turn every
    held claim back into an observation the moment the state came off disk. The
    `strain/l4`, `strain/l5` and `strain/l7` shape, applied to a tier whose
    content is not any number the gate reports.
    """
    subjects = ({"op": "census", "of": "reach"},
                {"op": "census", "of": "kind", "kind": "note"},
                {"op": "census", "of": "pairs"},
                {"op": "census", "of": "lost"},
                {"op": "description"})

    def build():
        state = _weighted_stream(l8.new_state(8, FIXTURE_CAP), (1, 3, 7), n=150)
        for subject in subjects[:2]:
            got = l8.query(state, subject)
            if got["status"] == "answer":
                state, _t = l8.ingest(state, FX.claim_payload(subject,
                                                              got["value"]))
        return state

    one, two = build(), build()
    require_equal(l8.snapshot(one), l8.snapshot(two),
                  "two identical replays produced different snapshots (§2.3)")
    require(len(one.described) > 0, "no claim was recorded, so this is vacuous")

    restored = l8.restore(l8.snapshot(one))
    require_equal(l8.snapshot(restored), l8.snapshot(one),
                  "the snapshot round trip is not byte-identical (§7.1)")
    require_equal(restored.described, one.described,
                  "the ledger did not survive serialization — every held claim "
                  "would become an observation the moment the state came off "
                  "disk, which is R9 clause 5's failure by another route")
    for subject in subjects:
        require_equal(l8.query(restored, subject), l8.query(one, subject),
                      "a restored state answers %r differently (§7.1's round "
                      "trip is about ANSWERS and not only about bytes)"
                      % (subject,))
