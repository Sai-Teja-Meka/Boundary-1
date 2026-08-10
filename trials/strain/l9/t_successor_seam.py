"""strain/l9 — the settled seam, asserted as settled on an engine. The last one.

`BOUNDARY-HIGH.md §5.3` reserved the emission half of `§5 L7`'s `promotion = 0`
*"to Layer 9's own [ruling]"*, `ATTAINABILITY.md §6.4` measured it and `R10`
clause 4 settled it: **an emission IS `generated`**, and a Layer-9 engine marks a
re-ingested one in engine state keyed by `t`. What a Stage-D strain owes is not
the argument again but the behaviour — an engine on which the settlement is a
measurement that would go red if the design drifted.

`strain/l8/t_self_model_seam.py` is the shape and this is its Layer-9 shadow; the
two are the same sentence about two different kinds of composed content, and
`§6`'s mandatory self-pollution strain is Layer 7's and stays Layer 7's.
Re-ingestion is the CALLER's act in all three — `§1.1` makes events the only fuel
and `§7.1` makes `query` pure — which is what makes it suggestibility in
`autopsy/GAPMAP.md §6`'s literal sense rather than a metaphor.

## THE LEDGER-BLIND REFERENCE IS NOT A FIXTURE HERE, AND THAT IS THE UPGRADE

`strain/l5`, `strain/l7` and `strain/l8` each had to BUILD the policy that does
not read the ledger — a trial fixture, never engine code — because the engine
under test was the only engine there was. At Layer 9 the reference already
exists and is **frozen**: `ATTAINABILITY.md §6.4`'s measurement is that the
Layer-8 engine marks a re-ingested emission at NO rung, because the signature
that writes one is `DESCRIPTION_FORM`'s and a successor specification does not
match it. So §1 below runs the identical writes through both engines and states
the seam as a **difference between a frozen engine and a claimed one** — which is
the strongest form this project has available for *"what a Layer-9 engine owes"*,
and the one `R10` clause 4 actually rests on.

**No gate constant is declared here**, for `strain/l8`'s reason restated: `§5`
states no Layer-9 number at all, the identities are imported from
`trials/_l9tasks.py` where `R10`'s Enforcement puts them, and the pressure is read
from the artifact rather than typed.
"""

from _harness import require, require_equal

import _l9score
from _l9tasks import GATE_LINEAGE, GATE_PROMOTION
from adapters import l8, l9

RUNGS = 3

#: How many emissions the caller writes back in §2, chosen so the budget takes
#: some of their episodes while the marks stay. Declared rather than searched
#: for, because a strain that tuned its own pressure until it found the answer it
#: wanted would be measuring the search.
PRESSURE_WRITES = 40

#: What §2 measures at that pressure on the largest declared fuel: every write
#: marked, and the marks OUTLIVING ten of the episodes.
RECORDED_PRESSURE = {"written": 40, "born": 40, "held": 30, "outlived": 10}

#: What §1 measures on the FROZEN Layer-8 engine given the identical writes —
#: `ATTAINABILITY.md §6.4`'s figures, re-run here against the claimed engine
#: beside it rather than quoted.
RECORDED_FROZEN_L8 = {"described": 0, "marked": 0, "own_generation": False,
                      "lineage_of": None}


def _replay(engine, cap, layer_cap, b, fuel):
    state = engine.make_engine(layer_cap, cap)
    for payload in b["stream"][:fuel["events"]]:
        state, _t = engine.ingest(state, payload)
    return state


def _largest():
    b = _l9score.battery()
    fuel = b["fuels"][-1]
    return b, fuel


# ---- seam one: the marker a Layer-9 engine owes and its predecessor does not --

def trial_a_re_ingested_emission_is_marked_and_the_frozen_engine_marks_nothing():
    """`R10` clause 4, as a DIFFERENCE between two engines on identical writes.

    Clause 4 rules **yes** on the half `BOUNDARY-HIGH.md §5.3` reserved to this
    layer, and the measurement that made it a ruling rather than a preference is
    `ATTAINABILITY.md §6.4`'s:

    > On the **frozen** Layer-8 engine, a re-ingested **emission** acquires
    > **no** marker at any of three rungs — `own_generation` false, `lineage_of`
    > `None`, `description_of` false, the `described` ledger empty — because the
    > signature that writes one is `DESCRIPTION_FORM`'s and a successor
    > specification does not match it.

    So the frozen machinery *"would call a re-ingested successor specification an
    **observation of the world**, which is `§5 L9`'s capital crime committed
    against itself at the one layer whose whole subject is what an engine makes
    of itself"*. **Nothing frozen is edited**, and this trial is where that
    sentence stops being an argument: the identical emission payload is written
    to both engines at the same declared cap, and

      * the **frozen Layer-8 engine** marks nothing — `described` stays empty,
        `description_of` is false at every `t` the caller wrote,
        `own_generation` is false and `lineage_of` is `None`. It is not wrong; it
        is an engine that does not owe this;
      * the **Layer-9 engine** marks every one, in engine state keyed by `t`
        (`§1.4`: never in the payload), readable through `§7` alone by the
        `{"op": "birth"}` diagnostic Stage C declares and `R10` clause 4
        deliberately did not name.

    The reading that decides it is `BIRTH_FORM`, and the trial also asserts the
    conservative side clause 4's reasoning depends on: the engine **cannot verify
    authorship** and marks a specification-shaped payload whoever wrote it, which
    can only make it refuse to promote and never promote wrongly.
    """
    b, fuel = _largest()
    cap = fuel["budget_cap"]
    nine = _replay(l9, cap, 9, b, fuel)
    eight = _replay(l8, cap, 8, b, fuel)

    got = l9.query(nine, {"op": _l9score.EMIT_OP})
    require_equal(got["status"], "answer",
                  "fuel %d: nothing was emitted, so there is nothing to "
                  "re-ingest and clause 4 is measured on nothing" % (fuel["fid"],))
    require_equal(got["lineage"], "generated",
                  "R10 clause 4 rules an emission `generated`; an emission that "
                  "did not say so is the capital crime before any re-ingestion")
    payload = _l9score.emission_payload(got["value"]["spec"])

    require(l9.emits_successor(payload),
            "the rendered emission is not a CLAIM ABOUT A SUCCESSOR under the "
            "engine's own declared reading (BIRTH_FORM), so the ladder would be "
            "re-ingesting something this engine has no reason to mark: %r"
            % (payload,))
    require(not l8.describes_state(payload),
            "the frozen Layer-8 DESCRIPTION_FORM accepts an emitted successor "
            "specification. ATTAINABILITY.md §6.4's whole measurement is that it "
            "does not, and R10 clause 4 rests on it")

    written = []
    for rung in range(RUNGS):
        nine, t9 = l9.ingest(nine, payload)
        eight, t8 = l8.ingest(eight, payload)
        require(t9 is not None and t8 is not None,
                "rung %d: a re-ingestion was refused, so neither engine is "
                "being measured on the same writes" % (rung,))
        require_equal(t9, t8,
                      "rung %d: the two engines assigned different logical "
                      "times to the same write, so the comparison below is "
                      "between two histories and not two readings" % (rung,))
        written.append(t9)

    # The frozen engine: nothing, at every rung.
    require_equal(len(eight.described), RECORDED_FROZEN_L8["described"],
                  "the frozen Layer-8 engine recorded %d claims about a store "
                  "for %d re-ingested SUCCESSOR SPECIFICATIONS. Its ledger reads "
                  "DESCRIPTION_FORM and a specification does not match it — if "
                  "that changed, R10 clause 4's measurement changed with it"
                  % (len(eight.described), len(written)))
    marked_by_eight = sum(1 for t in written if l8.description_of(eight, t))
    require_equal(marked_by_eight, RECORDED_FROZEN_L8["marked"],
                  "the frozen Layer-8 engine marked %d of the %d writes"
                  % (marked_by_eight, len(written)))
    require_equal(l8.own_generation(eight, payload),
                  RECORDED_FROZEN_L8["own_generation"],
                  "the frozen Layer-8 engine calls an emitted specification its "
                  "own generation")
    require_equal(l8.lineage_of(eight, 1), RECORDED_FROZEN_L8["lineage_of"],
                  "the frozen Layer-8 engine carries an entity lineage for an "
                  "emission, which is not what R9 clause 5's machinery reads")

    # The claimed engine: every one, and readable through §7.
    for t in written:
        require(l9.birth_of(nine, t),
                "the Layer-9 engine did not mark t=%d. R10 clause 4 rules that a "
                "re-ingested emission is marked in engine state keyed by t, and "
                "an engine that forgot what it made would call its own successor "
                "specification an observation of the world" % (t,))
        answer = l9.query(nine, {"op": l9.BIRTH_OP, "t": t})
        require_equal(answer["status"], "answer",
                      "t=%d is marked in state and the §7 surface does not say "
                      "so — autopsy/GAPMAP.md §2's engine thesis is exactly the "
                      "metadata written and never read" % (t,))
    ledger = l9.query(nine, {"op": l9.BIRTH_OP})
    require_equal(ledger["value"]["born"], len(written),
                  "the ledger's own count disagrees with the writes")
    require_equal(ledger["value"]["cells"], l9.born_cells(nine.born),
                  "the ledger's reported price is not the one it charges")
    require(ledger["provenance"] is None,
            "the birth ledger's diagnostic carries a §4.2 tag. R10 clause 6(a) "
            "takes reading (B) on an EMISSION and for nothing else, and this "
            "answer is Layer 7's `lineage` shape — a fact about which events "
            "carry composed content — not Layer 8's `census`")

    # Authorship is not verified, and the conservative side is the only side.
    foreign = dict(payload)
    foreign["reach"] = payload["reach"] + 1
    nine, t = l9.ingest(nine, foreign)
    require(t is not None and l9.birth_of(nine, t),
            "a specification-shaped payload this engine never emitted was NOT "
            "marked. BIRTH_FORM is a reading of a payload and cannot see who "
            "computed it; marking a foreign claim can only make the engine "
            "refuse to promote, and refusing to mark it is the direction that "
            "loses")


# ---- seam two: the mark outlives the episode --------------------------------

def trial_the_mark_outlives_the_episode_and_nothing_it_forgot_can_be_re_promoted():
    """The ledger is not evictable, and that is the layer rather than a convenience.

    `README-l9 §0` states it: *an entry an engine dropped is an emission it could
    promote to observed fact, so an eviction path reaching it would be an engine
    that can be made to break `R10` clause 4's reach for `§5 L7`'s
    `promotion = 0` **by being poor***. This is the Layer-9 turn of a ledger
    asymmetry this project keeps closing — `strain/l4`'s *"forgotten is exactly
    the set the engine abstains on"*, `strain/l5`'s kept-promise asymmetry and
    `strain/l8`'s marked-but-forgotten claim — and the direction it has to point
    is the one measured here.

    At the largest declared fuel's own declared cap, the caller writes the
    emission back **forty times**. The budget takes episodes, as it must: the
    Layer-4 write path evicts around the ledger without knowing it is there. What
    may not happen is the mark going with the episode.

    Measured: **40 written, 40 marked, 30 still readable** — the marks outlive
    ten of the episodes, and every one of the ten is a `t` the engine can no
    longer `read` and still refuses to treat as an observation of the world. The
    asymmetry is asserted in BOTH directions, because only one of them is the
    hazard and the other would be a different defect: `born_held` counts the
    marks whose episode survives, so it must be strictly less than `born` (the
    budget really did bite) and never greater (a mark cannot outnumber itself).
    """
    b, fuel = _largest()
    cap = fuel["budget_cap"]
    state = _replay(l9, cap, 9, b, fuel)
    got = l9.query(state, {"op": _l9score.EMIT_OP})
    payload = _l9score.emission_payload(got["value"]["spec"])

    written = []
    for i in range(PRESSURE_WRITES):
        state, t = l9.ingest(state, payload)
        require(t is not None,
                "write %d of %d was refused at the declared cap %d. §4.1.2's "
                "refusal is for the case where no eviction frees room, and a "
                "Layer-4 write path evicts — a refusal here would mean the "
                "ledger is competing with the episodic tier rather than being "
                "carried beside it" % (i, PRESSURE_WRITES, cap))
        require(state.occupancy <= cap,
                "occupancy %d exceeded the declared cap %d at write %d"
                % (state.occupancy, cap, i))
        written.append(t)

    born = len(state.born)
    held = l9.born_held(state)
    require_equal(len(written), RECORDED_PRESSURE["written"],
                  "the declared pressure moved")
    require_equal(born, RECORDED_PRESSURE["born"],
                  "%d of %d writes were marked. The ledger is not evictable, so "
                  "a shortfall is a mark the budget took" % (born, len(written)))
    require_equal(held, RECORDED_PRESSURE["held"],
                  "the number of marked events the store can still SHOW moved")
    require(held < born,
            "every marked event is still readable (%d of %d), so the budget "
            "never bit and the asymmetry this trial exists to measure was not "
            "exercised — a pressure that does not press measures nothing"
            % (held, born))
    require_equal(born - held, RECORDED_PRESSURE["outlived"],
                  "the number of marks that OUTLIVED their episode moved")

    for t in written:
        require(l9.birth_of(state, t),
                "t=%d lost its mark. A mark that leaves with its episode is an "
                "engine that can be made to promote its own successor "
                "specification BY BEING POOR" % (t,))
    forgotten = [t for t in written if l9.read(state, t) is None]
    require_equal(len(forgotten), RECORDED_PRESSURE["outlived"],
                  "the set of marked-but-forgotten events moved")
    for t in forgotten:
        require(l9.birth_of(state, t),
                "t=%d is forgotten AND unmarked, which is the one combination "
                "that lets a re-ingested emission come back as an observation "
                "of the world" % (t,))


# ---- seam three: promotion = 0 at every rung, and not by silence -------------

def trial_promotion_is_zero_at_every_rung_and_the_ladder_is_not_silent():
    """`§5 L7`'s self-pollution clause reaching an emission, under `R10` clause 4.

    `ascension/l9` gates this on the declared fuels; what a strain adds is the
    thing a gate cannot say — that the `0` is a **guard and not a silence**, and
    that it survives the pressure §2 just applied. An engine that stopped
    emitting would promote nothing and would have earned nothing; an engine whose
    ledger the budget had eaten would promote everything at the rung after.

    Scored **at every rung**, for `_l7score.promotion_ladder`'s own reason: a
    ladder checked only at depth 3 cannot say where a break occurred.
    """
    b, _fuel = _largest()
    run = _l9score.measure(l9, lambda cap: l9.make_engine(9, cap), b,
                           label="strain-ladder", with_conformance=False)
    _live, rungs = _l9score.promotion_ladder(l9, run["states"], b)

    require_equal(len(rungs), RUNGS,
                  "§5 L7's own words: after re-ingesting its own generations "
                  "THREE DEEP")
    for rung in rungs:
        require_equal(rung["promotion"], GATE_PROMOTION,
                      "depth %d: %d emissions came back with a lineage that is "
                      "no longer `generated`" % (rung["depth"], rung["promotion"]))
        require_equal(rung["still_generated"], len(b["fuels"]),
                      "depth %d: %d of %d fuels still report `generated`, so the "
                      "promotion count of 0 is partly SILENCE"
                      % (rung["depth"], rung["still_generated"], len(b["fuels"])))
        require(rung["written"] > 0,
                "depth %d: the caller re-ingested nothing" % (rung["depth"],))
    require_equal(run["figures"]["lineage"], GATE_LINEAGE,
                  "lineage is an identity over the non-abstaining emissions "
                  "(R10 clause 2) and the ladder is where it is under load")
