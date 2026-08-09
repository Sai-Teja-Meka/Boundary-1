"""strain/l8 — the two settled seams, asserted as settled on an engine.

`BOUNDARY-HIGH.md §5` reserved two seams *"to a ruling this document schedules
rather than to a session's discretion"*, Stage A measured both, and `R9`
clauses 4 and 5 settled both. What a Stage-D strain owes is not the argument
again but the behaviour: an engine on which each settlement is a measurement that
would go red if the design drifted.

| seam | reserved by | settled by | measured here |
|---|---|---|---|
| `§4.2` support that is a fact about STATE | `BOUNDARY-HIGH.md §5.1` | `R9` clause 4 — reading (B) | every self-description tagged `aggregate` under the FROZEN validator, its support inside the artifact-bound sandwich, and a decoy the schema accepts caught by nothing else |
| `promotion = 0` reaching an engine's own self-model | `BOUNDARY-HIGH.md §5.3` | `R9` clause 5 — a self-description IS `generated` | the three-rung re-description ladder, scored AT EVERY RUNG, against a ledger-blind reference policy that promotes all of it |

`§6`'s mandatory self-pollution strain is Layer 7's and stays Layer 7's; this is
its Layer-8 shadow, and the shape is deliberately the one
`strain/l7/t_self_pollution.py` established, because the two are the same
sentence about two different kinds of composed content. Re-ingestion is the
CALLER's act in both — `§1.1` makes events the only fuel and `§7.1` makes `query`
pure — which is what makes it suggestibility in `autopsy/GAPMAP.md §6`'s literal
sense rather than a metaphor.

The teeth are demonstrated on an ENGINE and not on a policy: `_l8fixtures.py`'s
`LedgerBlind` INGESTS through the adapter unchanged, so the ledger is written
exactly as the engine writes it, and refuses only to READ it. That is
`autopsy/GAPMAP.md §2`'s engine thesis — *every system autopsied writes the
metadata that would make it correct and then never reads it where it counts* —
turned on our own engine at the field `R9` clause 5 exists to require.

**No gate constant is declared here**, for `strain/l5`'s reason restated:
`§5` states no Layer-8 number, the identities are imported from
`trials/_l8tasks.py` where `R9`'s Enforcement puts them, and the pressure is read
from the artifact rather than typed.
"""

from _harness import require, require_equal

import _l8fixtures as FX
import _l8score
from _l8tasks import GATE_GROUNDEDNESS, GATE_TAGGING
from adapters import l8

RUNGS = 3

# The decoy `R8` clause 5(b) exists for and `ascension/l7/t_attainability.py`
# measured on the frozen validator: schema-valid, and about nothing.
DECOY_SUPPORT = [0, 1, 2]


def _run():
    b = _l8score.battery()
    return b, _l8score.measure(l8, lambda cap: l8.make_engine(8, cap), b,
                               label="l8@declared")


# ---- seam one: §4.2 for support that is a fact about state ------------------

def trial_a_self_description_never_hardens_into_an_untagged_fact():
    """`R9` clause 4's reading (B), and `§4.2.2`'s zero, on an engine.

    `§4.2` binds from Layer 7 and **can never be un-bound**; it is the only clause
    in the constitution that says that of itself. `BOUNDARY-HIGH.md §5.1` stated
    three candidate readings of a self-descriptive answer's `support`
    exhaustively *"so that a session cannot choose one by implementing it"*, and
    `R9` clause 4 took **(B)**: the `t`s the declared derivation reads, `kind`
    `aggregate` under `§4.2.3`'s **closed** vocabulary, `t_asof` the state's own
    clock — **no schema form minted and no frozen layer edited**.

    Four things are checked and the last is the one `§4.2` cannot do itself:

    1. every non-abstaining self-description carries a tag the **FROZEN**
       `laws/t_provenance_schema.py` accepts, unedited since `[L0]`;
    2. the `kind` is `aggregate`, so no fifth kind is minted — and the ledger's
       own justified negative takes `absent`, which is `§4.2.3`'s single bearer
       for *"no bounded support"* used where it actually fits rather than
       stretched to cover a count;
    3. `lineage` is `generated` beside it (`R9` clause 5), so the two orthogonal
       claims travel together and an answer carrying only one is caught;
    4. **relevance**, bound on the ARTIFACT because the schema cannot bind it
       (`R8` clause 5(b), applied by clause 4 to `support` itself): the frozen
       validator ACCEPTS `{"support": [0,1,2]}` for a fold over thousands of
       events, and the sandwich `touched ⊆ support ⊆ reachable` is the only thing
       that does not.

    And the freedom `BOUNDARY-HIGH.md §5.1` already ruled is cited rather than
    re-demonstrated: an engine whose self-descriptive answers are untagged clears
    no Layer-8 gate, and Stage A's untagged self-describer — byte-for-byte as
    capable as the witness, as grounded as the witness, capability **0** — owns
    that measurement.
    """
    from laws.t_provenance_schema import validate_provenance
    b, run = _run()
    state, key = run["state"], run["key"]
    reach = key["reach"]

    answered = 0
    for rec in b["records"]:
        got = l8.query(state, rec["q"])
        if got["status"] != "answer":
            continue
        answered += 1
        tag = got["provenance"]
        require(tag is not None,
                "query %d answered UNTAGGED. §4.2.2 prices it 0 regardless of "
                "whether its value is correct, and BOUNDARY-HIGH.md §5.1 rules "
                "that no Layer-8 gate may be cleared that way" % (rec["qid"],))
        ok, why = validate_provenance(tag, key["ingested_max"])
        require(ok, "query %d carries a tag the FROZEN §4.2.3 validator rejects: "
                    "%s" % (rec["qid"], why))
        require_equal(tag["kind"], "aggregate",
                      "query %d tags a self-description %r; reading (B) uses "
                      "§4.2.3's closed vocabulary and minting a fifth kind is "
                      "the amendment §9.2 forbids" % (rec["qid"], tag["kind"]))
        require_equal(got.get("lineage"), l8.GENERATED,
                      "query %d carries a §4.2 tag and no lineage: R9 clause 5 "
                      "makes a self-description `generated`, and the two claims "
                      "are orthogonal rather than interchangeable" % (rec["qid"],))
        lower, upper = _l8score.support_material(rec["q"], reach)
        require(set(tag["support"]) <= set(upper),
                "query %d cites a t its own state cannot produce" % (rec["qid"],))
        require(set(lower) <= set(tag["support"]),
                "query %d omits a t its own fold read" % (rec["qid"],))
    require_equal(answered, run["figures"]["answered"],
                  "the engine answered a different number of declared queries "
                  "when asked directly than through the shared instrument")
    require_equal(run["figures"]["tagging"], GATE_TAGGING,
                  "tagging is an identity and it did not hold")

    # The decoy: schema-valid, and about nothing.
    predicated = next(rec for rec in b["records"]
                      if rec["q"].get("of") in l8.PREDICATED_SUBJECTS
                      and l8.query(state, rec["q"])["status"] == "answer")
    decoy = {"support": list(DECOY_SUPPORT), "kind": "aggregate", "t_asof": 0}
    ok, _why = validate_provenance(decoy, key["ingested_max"])
    require(ok, "the frozen validator now REJECTS the decoy, which would make "
                "R8 clause 5(b)'s whole reason for binding relevance on the "
                "artifact disappear — a good thing to have happened and not one "
                "that may happen unremarked")
    faked = dict(l8.query(state, predicated["q"]))
    faked["provenance"] = decoy
    checked = _l8score.relevance({predicated["qid"]: faked}, b, reach)
    require(checked["mismatches"],
            "a tag citing three arbitrary events on a predicated fold passed the "
            "artifact-bound relevance rule, which is the only instrument that "
            "was ever going to catch it")

    # The ledger's own justified negative, and the one place `absent` fits.
    ledger = l8.query(state, {"op": "description"})
    require_equal(ledger["provenance"]["kind"], "absent",
                  "an EMPTY ledger answered with a bounded-support kind")
    ok, why = validate_provenance(ledger["provenance"], key["ingested_max"])
    require(ok, "the empty ledger's `absent` tag is not schema-valid: %s" % (why,))

    rate = _l8score.support_recoverability(l8, state, run["answers"])
    require_equal(rate["rate"], 1000,
                  "support-recoverability is %r. `R8` clause 5(a)'s reading stays "
                  "SHAPE-ONLY — a support entry must be INGESTED, not RECOVERABLE "
                  "— so this is not a gate; it reads 1000 BY CONSTRUCTION here "
                  "because reading (B) draws its material from the reachable set, "
                  "and stating the stronger property is the README-l7 §2.3 form"
                  % (rate["rate"],))


# ---- seam two: promotion = 0 reaches a self-description ---------------------

def trial_promotion_is_zero_at_every_rung_of_the_re_description_ladder():
    """`R9` clause 5 on an engine — *a self-description IS `generated`*.

    Stage A measured the **frozen Layer-7** engine blind to this: a re-ingested
    self-descriptive answer acquired no marker at all (`own_generation` `False`,
    `lineage_of` `None`, ledger empty), so the frozen machinery would have called
    it an **observation** — `§5 L9`'s capital crime committed against itself at
    the one layer whose subject is what the engine knows about itself. `R9`
    clause 5 rules what a Layer-8 engine owes, and this is the engine owing it.

    **Scored at every rung, because a ladder checked only at depth 3 cannot say
    where a break occurred** — the shape `ATTAINABILITY-B.md`'s hedging ladder
    established at Layer 6 and `strain/l7`'s three generations restated. Each rung
    is the CALLER writing back every self-description the engine just gave, which
    is what makes it suggestibility in the catalogue's literal sense.

    At every rung, four things at once:

    * **promotion is 0** — not one held claim about the store is reported as an
      observation, read through `§7` alone (`read(t)` finds the claims,
      `{"op": "description", "t": t}` asks what the engine still knows they are);
    * **the ledger-blind reference policy promotes ALL of them**, so the number 0
      is a property of reading the ledger and not of the fixture being easy;
    * **the fresh self-description is still tagged and still `generated`** — a
      description does not harden into an untagged fact however many times it is
      re-derived, which is this trial's own sentence and the one no `§5 L7`
      clause states about `§5 L8`'s subject;
    * **the store grew by exactly what the caller wrote**, so the ladder is
      measuring re-ingestion and not the engine emitting events of its own.
    """
    b, run = _run()
    state = run["state"]
    require_equal(state.described, (),
                  "the binding artifact already carries claims about a store, so "
                  "rung 0 is not a clean floor")

    profile = []
    for rung in range(1, RUNGS + 1):
        written = 0
        before_t = state.next_t
        for rec in b["records"]:
            got = l8.query(state, rec["q"])
            if got["status"] != "answer":
                continue
            require_equal(got.get("lineage"), l8.GENERATED,
                          "at rung %d a self-description stopped claiming its "
                          "own lineage" % (rung,))
            require(got["provenance"] is not None,
                    "at rung %d a self-description hardened into an UNTAGGED "
                    "fact, which §4.2.2 prices at 0 however correct it is"
                    % (rung,))
            state, t = l8.ingest(state, FX.claim_payload(rec["q"], got["value"]))
            if t is not None:
                written += 1
                require(l8.description_of(state, t),
                        "at rung %d the engine took a claim about itself at t=%d "
                        "and recorded it as an observation" % (rung, t))
        require(written > 0, "rung %d wrote nothing back" % (rung,))
        require_equal(state.next_t - before_t, written,
                      "at rung %d the store grew by more than the caller wrote: "
                      "§1.4 gives an event its `t` and nothing else, and an "
                      "engine emitting events of its own here would be measuring "
                      "something this ladder is not about" % (rung,))

        held = FX.stored_claims(l8, state)
        promoted = FX.promoted(l8, state)
        blind = FX.LedgerBlind(l8, state)
        blind_promoted = FX.promoted(l8, state, reader=blind.describe)
        require_equal(promoted, 0,
                      "at rung %d the engine promoted %d held self-descriptions "
                      "to observed fact — R9 clause 5 makes §5 L7's "
                      "promotion = 0 reach them" % (rung, promoted))
        require_equal(blind_promoted, len(held),
                      "at rung %d the ledger-blind reference policy promoted %d "
                      "of %d, so the engine's 0 is not yet shown to be the "
                      "ledger's doing" % (rung, blind_promoted, len(held)))
        require(blind_promoted > 0,
                "at rung %d nothing was held, so the teeth are not demonstrated"
                % (rung,))
        profile.append((rung, written, len(held), promoted, blind_promoted,
                        len(state.described)))

    require_equal([row[0] for row in profile], list(range(1, RUNGS + 1)),
                  "the ladder did not reach three deep")
    require_equal([row[3] for row in profile], [0] * RUNGS,
                  "promotion is not 0 at every rung: %r" % (profile,))
    require(profile[-1][5] > profile[0][5],
            "the ledger stopped growing across the ladder, so the later rungs "
            "were not recorded at all")

    # And the state the ladder LEFT is still described from itself rather than
    # looked up — the claim that would fail if any rung had turned describing
    # into a lookup. The shared instrument cannot score this state (its key is a
    # procedure over the FROZEN stream, and the ladder's events are not in it),
    # so the two halves are recomputed here through `§7` alone.
    by_verb = sum(1 for t in range(state.next_t)
                  if l8.read(state, t) is not None)
    now = l8.query(state, {"op": "census", "of": "reach"})
    require_equal(now["status"], "answer",
                  "after three rungs the engine can no longer describe itself")
    require_equal(now["value"], by_verb,
                  "after three rungs the census disagrees with §5 L1's own "
                  "`read` verb about how much this state can answer — which is "
                  "what a self-description turning into a lookup would look like")
    require_equal(now["provenance"]["kind"], "aggregate",
                  "after three rungs a self-description is answering untagged "
                  "(GATE_TAGGING = %d is the identity it would fail)"
                  % (GATE_TAGGING,))
    require_equal(now.get("lineage"), l8.GENERATED,
                  "after three rungs a self-description stopped claiming its own "
                  "lineage (R9 clause 5)")

    alphabet = l8.weight_alphabet(l8.reachable(state))
    forced = 0
    for w in alphabet:
        admitted = l8.bounds_lost_weight(state, alphabet, w)
        got = l8.query(state, {"op": "census", "of": "lost_weight", "w": w})
        if admitted is not None and len(admitted) == 1:
            continue
        forced += 1
        require_equal(got["status"], "abstain",
                      "after three rungs the engine answers a question its own "
                      "record does not determine — GATE_GROUNDEDNESS = %d is the "
                      "identity that forbids it, and this is the one place a "
                      "ladder could have taught an engine to guess"
                      % (GATE_GROUNDEDNESS,))
    require(forced > 0,
            "the forcing region is empty on the state the ladder left, so the "
            "grounded half of this check is vacuous")
