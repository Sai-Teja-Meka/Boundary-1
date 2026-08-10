"""ops/dogfood — the self-description surface (`shell/dogfood/consolidate.py`, `[L8]`).

`[L8] [DOGFOOD]`. The store's derived view now replays through
`core/layers/l8_self_description.py`, and the upgrade is that **the store
describes itself**: the report renders `§5 L8`'s census — grounded claims with
their grounding cites, scored abstentions where the state is silent — every
self-descriptive answer tagged under `R9` clause 4's reading (B), and `iid 3`'s
shell half discharged by supplying that same reading to the diagnostics that can
carry it. `§7.1`'s three verbs are unchanged and no new one is added
(`BOUNDARY-HIGH.md §5.2`, the fourth ratification of the same argument).

These trials hold the surface to seven things:

  * the upgrade is **zero-cost on this fuel**, for a reason five layers old: the
    self-description ledger records a claim the CALLER wrote back, nothing
    derived is ever written back to this store, so `L8State`'s one field is empty
    and the derived body differs from the Layer-7 body in exactly two branches;
  * **every self-descriptive answer is tagged**, `aggregate` under reading (B)
    with `generated` lineage beside it, and the tag passes the **frozen**
    `laws/t_provenance_schema.py` validator — no schema form minted (`§9.2`);
  * the **cite is inside the harness's own sandwich**, `touched ⊆ support ⊆
    reachable`, checked from outside the engine on every answered subject;
  * the census **abstains where the state is silent**, and the abstentions are
    kept as rows because `§3.0` pays a correct one exactly what it pays a correct
    answer;
  * **the forcing region is empty on this fuel and the census is not vacuous**:
    this reading emits no `importance`, so the weight alphabet is a singleton and
    `x = count` is always solvable — and on a fixture whose alphabet has three
    members the same surface ABSTAINS, and answers again when the record's
    `(count, mass)` admits one composition. `README-l8 §2.1`'s both-directions
    strain, in the shell;
  * **`iid 3`'s shell half**: five of the six diagnostics answer tagged under
    reading (B), `count` is BLOCKED with its reason measured rather than quoted,
    and the blocked set is exactly `count` — an ordinary verb losing its tag is a
    different finding and may not pass as this one;
  * the **`earned` warrant** is applied to a self-description and to nothing
    else, so the surface cannot file an engine's computed certainty as a
    fall-through or a fall-through as a computed certainty.

The committed store is only ever read. Every trial that writes uses an in-memory
derived state.
"""

import os

from _harness import require, require_equal, skip

from laws.t_provenance_schema import validate_provenance

from core.serialize import decode, encode
from core.layers import l2_recall as ledger
from core.layers import l7_generation as l7
from core.layers import l8_self_description as l8
from core.layers import l9_birth as l9
from shell.dogfood import consolidate as co
from shell.dogfood import event as ev
from shell.dogfood import store as st


def _summary(move, line, questions=()):
    return {"project": "trial-project", "move": move,
            "decisions": ["a decision"], "files_touched": [],
            "open_questions": list(questions), "log_line": line}


STREAM = [
    _summary("FORGE", "[L1] [FORGE] retention <suite: 72/72 green> <anchors: born>"),
    _summary("ASCEND", "[L2] [ASCEND] recall <suite: 98/98 green> <anchors: l1 intact, l2 born>",
             questions=["where did this answer come from?"]),
    _summary("DOGFOOD", "[L8] [DOGFOOD] first-run <suite: 105/105 green>"),
]


def _records():
    return [{"payload": ev.build_payload(s), "t": i} for i, s in enumerate(STREAM)]


def _rendered(budget_cap=None):
    """`(text, seen, state, origin, entities, records)` — the report as rendered."""
    records = _records()
    cap = co.DERIVED_BUDGET if budget_cap is None else budget_cap
    state, origin, sessions, entities, refused = co.derive(records, budget_cap=cap)
    require(refused is None, "the cap must admit the whole stream")
    seen = []
    lines = co.report(state, origin, sessions, entities, records, seen=seen)
    return "\n".join(lines), seen, state, origin, entities, records


# ---- 1. the third zero-state, and its cause is not the second one's ----------

def trial_layer_8_costs_this_store_nothing_and_the_reason_is_the_l4_refusal():
    """`README-l8 §0.2`'s one field, empty on this fuel — and empty for a reason.

    `L8State` adds exactly one field: a ledger, keyed by `t`, of the
    self-descriptions the CALLER wrote back, which is the only shape available
    because `§7.1` makes `query` pure and an engine therefore cannot record what
    it ANSWERED. This shell never writes a derivation back — the `[L4]` refusal,
    made against `autopsy/mem0`'s indistinguishable inferred and stated facts —
    so no census answer is ever re-ingested and the ledger has nothing to mark.

    **The three zero-states have three different causes and that is the claim.**
    Layer 6 added no field because `§5.1 L6` said confidence comes *from existing
    state*; Layer 7 added one this reading gives nothing to record; Layer 8 adds
    one this shell's own five-layer-old refusal keeps empty. A trial that only
    asserted `occupancy` equal would pass for any of the three reasons, so the
    branch names are asserted too.

    **Note added 2026-08-10 (`[L9] [DOGFOOD]`).** The replay moved on to
    `l9_birth`, so this trial is ADVANCED rather than relaxed, in the shape
    `[L7]` and `[L8]` already used twice: the Layer-8 negative is now asserted
    THROUGH the layer above it. `L9State` adds `born` and it is empty here for
    the SAME reason `described` is, which is the sentence the fourth zero-state
    adds to the third — the causes stop being three and become *three and a
    repeat*, and the repeat is the `[L4]` refusal paying for a second layer.
    `t_birth.py` owns the Layer-9 half on its own terms.
    """
    records = _records()
    eight, _origin, _s, entities, refused = co.derive(records)
    require(refused is None, "the default cap must admit the whole stream")
    require_equal(eight.layer_cap, l9.LAYER, "the derived replay must be Layer 9")
    require_equal(eight.described, (),
                  "the self-description ledger must be empty: this shell writes "
                  "no derivation back, so nothing it computes is ever re-ingested")
    require_equal(eight.born, (),
                  "and the birth ledger must be empty for the SAME reason, which "
                  "is the fourth zero-state's whole content (README-l9 §0.2)")

    seven = l7.make_engine(l7.LAYER, budget_cap=co.DERIVED_BUDGET)
    for record in records:
        for derived in co.derived_stream(record["payload"], entities):
            seven, t = l7.write(seven, derived)
            require(t is not None, "the Layer-7 control replay must not refuse")

    require_equal(eight.occupancy, seven.occupancy,
                  "the Layer-9 replay must occupy exactly what the Layer-7 replay "
                  "occupied — the 1 cell a described entry costs and the 1 cell a "
                  "birth entry costs would both be visible here (README-l8 §0.2 "
                  "and README-l9 §0.2 price them under rule P)")

    body8 = decode(l9.snapshot(eight))["body"]
    body7 = decode(l7.snapshot(seven))["body"]
    require_equal(body8["described"], [], "the serialized ledger must be empty too")
    require_equal(body8["born"], [], "and so must the Layer-9 one")
    differing = sorted(k for k in set(body8) | set(body7)
                       if encode(body8.get(k)) != encode(body7.get(k)))
    require_equal(differing, ["born", "described", "layer_cap"],
                  "a Layer-9 replay of this store must hold EXACTLY what the "
                  "Layer-7 replay held apart from the cap it records and two "
                  "empty ledgers; these branches differ: %s" % differing)

    # And the engine's own diagnostic says the same thing through §7.1, which is
    # the only channel this shell is allowed to learn it from.
    answer = co.ask(eight, {"op": "description"})
    require_equal(answer["status"], "answer", "the ledger diagnostic must answer")
    require_equal(answer["value"], {"described": 0, "cells": 0, "held": 0},
                  "0 claims, 0 cells, 0 showable")
    require_equal(co.tag_of(answer), "absent",
                  "an empty ledger IS a justified negative, which is the one thing "
                  "§4.2.3's `absent` bearer glosses as — R9 clause 4 declined that "
                  "identification for a CENSUS and it is right here")
    require_equal(list(co.support_of(answer)), [],
                  "and `absent` is the only kind an empty support is lawful under")


# ---- 2. every self-descriptive answer is tagged, and the tag is lawful -------

def trial_every_census_answer_carries_a_reading_B_tag_the_frozen_validator_accepts():
    """`R9` clause 4 on this store's own state, checked against the FROZEN schema.

    A self-descriptive answer's `provenance.kind` is `aggregate` — a member of
    `§4.2.3`'s **closed** four, unchanged and unextended — its `support` is the
    `t`s the fold read, its `t_asof` the state's own clock, and `R8` clause 4's
    `lineage` rides beside it saying what the ITEM is. The validator is the one
    `laws/t_provenance_schema.py` has carried since `[L0]`: if a tag this surface
    renders needed a new form to be lawful, that would be `README-l7 §5`'s
    *amendment wearing a fix's clothes* and `§9.2` forbids it.
    """
    _text, _seen, state, _origin, entities, _records = _rendered()
    rows, ledger_answer = co.self_description(state, entities)
    require(rows, "the declared census class must not be empty")

    answered = 0
    for label, _subject, answer in rows + [("ledger", "description", ledger_answer)]:
        if answer["status"] != "answer":
            require_equal(co.tag_of(answer), "abstain",
                          "%s abstained and must be rendered as an abstention"
                          % label)
            continue
        answered += 1
        require(co.tag_of(answer) in ("aggregate", "absent"),
                "%s answered with the tag %r; reading (B) states `aggregate` for "
                "a fold and `absent` only for a justified negative"
                % (label, co.tag_of(answer)))
        require_equal(answer["lineage"], co.GENERATED,
                      "%s is composed content ABOUT the store, so R9 clause 5 "
                      "rules its item `generated` and §5 L7's promotion=0 reaches "
                      "it" % label)
        ok, why = validate_provenance(answer["provenance"], state.next_t - 1)
        require(ok, "%s carries a tag the FROZEN §4.2 validator rejects (%s) — no "
                    "schema form may be minted for this surface" % (label, why))
    require(answered > 1, "the census must have answered something")


def trial_a_census_cite_stays_inside_the_harnesss_own_sandwich():
    """`touched ⊆ support ⊆ reachable`, checked from OUTSIDE the engine.

    `README-l8 §1.3` states the citing rule — *cite the narrowest set the
    subject's own predicate names, and the whole reachable set where the subject
    names none* — and `_l8score.support_material` bounds it rather than fixing
    it. This is that bound applied to the answers THIS surface renders, computed
    from `l8.reachable` and from the subject's own predicate and never from the
    engine's `census_support`, so a citing rule that drifted would be caught here
    and not only in the layer's own battery.
    """
    _text, _seen, state, _origin, entities, _records = _rendered()
    rows, _ledger = co.self_description(state, entities)
    reach = set(l8.reachable(state))
    require(reach, "the derived state must be able to show something")

    for label, subject, answer in rows:
        if answer["status"] != "answer":
            continue
        support = set(co.support_of(answer))
        require(support, "%s answers and must cite something (§4.2.3 admits an "
                         "empty support only for `absent`)" % label)
        require(support <= reach,
                "%s cites %d t outside the reachable set — the relevance rule "
                "this layer is scored under is support ⊆ reachable"
                % (label, len(support - reach)))
        if subject in l8.PREDICATED_SUBJECTS:
            require(len(support) <= len(reach),
                    "%s is a predicated subject and cites more than the whole "
                    "reachable set" % label)


# ---- 3. the silences are the state's, and they are rows ----------------------

def trial_the_census_abstains_where_the_state_is_silent_and_the_row_stays():
    """`§7.3` and `§3.0`: a correct abstention is worth a correct answer.

    The declared class deliberately asks about subjects this reading cannot
    produce — the two `COMPOSITION_KINDS`, the engine's set-once `origin`, the
    weights `corpora/l8describe` carries and this store does not, an entity id
    `project_entities` never mints, a chain floor longer than the stream. Every
    one must ABSTAIN, and every one must be a printed ROW: an emptiness that is
    not a row is a silence, which is the shape the `[L6]` census fixed for
    `origin` two layers down.
    """
    text, _seen, state, _origin, entities, _records = _rendered()
    rows, _ledger = co.self_description(state, entities)
    by_label = {label: answer for label, _s, answer in rows}

    must_abstain = ["kind=%s" % k for k in co.COMPOSITION_KINDS]
    must_abstain += ["key=origin", "weight=3", "weight=7", "entity_pairs=0",
                     "chain>=%d" % (state.next_t + 1)]
    for label in must_abstain:
        require(label in by_label, "the declared class must ASK %r" % label)
        require_equal(by_label[label]["status"], "abstain",
                      "%r answered; the subject is not in this state, and an "
                      "answer there would be the fabrication §3.0 prices at 0"
                      % label)
        require("  %s " % label in text,
                "%r must be a printed row and not a silence" % label)

    grounded = [label for label, _s, a in rows if a["status"] == "answer"]
    require(len(grounded) > 10,
            "the census must also GROUND most of its class, or it is measuring "
            "the reading's poverty rather than the store's state")


# ---- 4. the forcing region: empty here, and the surface is not vacuous -------

def trial_the_forcing_region_is_empty_on_this_fuel_by_arithmetic():
    """The mandatory `[L8] [DOGFOOD]` measurement, stated as a property of the reading.

    `README-l8 §1.2`'s middle branch — the record only BOUNDS the answer, so the
    engine abstains rather than guess about itself — is what `groundedness = 1000`
    exists to protect and the one place a self-description can be wrong for being
    confident. It needs a weight alphabet with three members. `grammar_weight`
    reads a payload's `importance` field and defaults to 1, and this reading emits
    none, so the alphabet this state recovers from itself is a SINGLETON and
    `x = count` is uniquely solvable at every cap.

    The disjointness is asserted as the CAUSE — `ASSERTION_FORMS` and the summary
    schema between them cannot emit an `importance` — so a session that widened
    the reading goes red here rather than quietly changing what the census means.
    """
    require_equal(ev.KIND, co.SUMMARY_KIND, "the schema this reading emits")
    for record in _records():
        for derived in co.derived_stream(record["payload"], {"trial-project": 1}):
            require("importance" not in derived,
                    "this reading emitted a grammar weight: the singleton "
                    "alphabet below is no longer a property of the reading")

    for cap in (co.DERIVED_BUDGET, 4000, 1200):
        state, _o, _s, entities, _r = co.derive(_records(), budget_cap=cap)
        alphabet = l8.weight_alphabet(l8.reachable(state))
        require_equal(list(alphabet), [1],
                      "at cap %d the alphabet is %s; the forcing region's whole "
                      "premise is three unknowns against two equations"
                      % (cap, alphabet))
        for w in alphabet:
            answer = co.ask(state, {"op": "census", "of": "lost_weight", "w": w})
            require_equal(answer["status"], "answer",
                          "a single-member alphabet makes lost_weight(%d) "
                          "uniquely solvable, so the engine must ANSWER it at "
                          "cap %d" % (w, cap))

    text, _seen, _state, _o, _e, _r = _rendered()
    require("THE FORCING REGION IS EMPTY ON THIS FUEL" in text,
            "and the report must say so rather than leave the reader to notice "
            "that no abstention above is the interesting kind")


def trial_the_same_surface_abstains_when_the_record_only_bounds_the_answer():
    """The teeth: the census is measuring something, and this is what it looks like.

    `README-l8 §2.1`'s strain, in the shell and in BOTH directions. One fixture
    stream, three grammar weights, replayed at two caps:

      * at the tight cap the record's `(count, mass)` admits several compositions
        and the engine ABSTAINS on every `lost_weight` — the state BOUNDS the
        answer and does not fix it;
      * at the looser cap the same question is uniquely solvable and the same
        engine ANSWERS, correctly, checked against the fixture's own stream.

    Nothing about the engine changes between the two runs. What changes is the
    evidence, and the answer follows it — which is `humility/l4`'s pigeonhole
    asked from the inside, and the reason a census that could only ever report a
    number would be indistinguishable from one that was not wired up.
    """
    def build(cap):
        state = l8.make_engine(l8.LAYER, budget_cap=cap)
        for i in range(120):
            payload = {"kind": "note", "id": i, "importance": (1, 3, 7)[i % 3],
                       "text": "x" * (1 + i % 3)}
            state, t = l8.write(state, payload)
            require(t is not None, "the fixture must not be refused at cap %d" % cap)
        return state

    tight = build(400)
    loose = build(600)
    for state, cap in ((tight, 400), (loose, 600)):
        require_equal(list(l8.weight_alphabet(l8.reachable(state))), [1, 3, 7],
                      "the fixture's alphabet must have three members at cap %d"
                      % cap)
        require(state.forgetting.count > 0,
                "and the fixture must actually have lost something at cap %d" % cap)

    seen = []
    forced = [co.ask(tight, {"op": "census", "of": "lost_weight", "w": w}, seen)
              for w in (1, 3, 7)]
    require(all(a["status"] == "abstain" for a in forced),
            "at the tight cap the record admits several compositions, so an "
            "answer would be the engine guessing about itself — the one thing "
            "groundedness exists to catch")
    require(all(row["tag"] == "abstain" for row in seen),
            "and the surface renders each as an abstention rather than a zero")

    determined = [co.ask(loose, {"op": "census", "of": "lost_weight", "w": w})
                  for w in (1, 3, 7)]
    require(all(a["status"] == "answer" for a in determined),
            "at the looser cap the same questions are uniquely solvable and the "
            "same engine must answer them")
    require_equal(sum(a["value"] for a in determined), loose.forgetting.count,
                  "and the three answers must partition what was lost — checked "
                  "against the record and not against the engine's own claim")
    for answer in determined:
        require_equal(answer["lineage"], co.GENERATED,
                      "a determined self-description is still `generated`")
        ok, why = validate_provenance(answer["provenance"], loose.next_t - 1)
        require(ok, "and still carries a lawful §4.2 tag (%s)" % why)


# ---- 5. iid 3's shell half: reading (B) on the diagnostics -------------------

def trial_reading_b_serves_five_diagnostics_and_count_is_blocked_with_its_reason():
    """`iid 3`'s shell half, and the one blocker rendered as a row.

    `R9` clause 4 makes reading (B) AVAILABLE to `consolidation`, `count`,
    `profile`, `prospection`, `calibration` and `lineage`, and ORDERS it for none;
    the engine tags the class `§5 L8` makes its subject and no more. So the shell
    supplies the reading for the answers IT renders, and three things must hold
    or the supply is a laundering:

      * the served set and the blocked set partition the six, and the blocked set
        is EXACTLY `count` — an ordinary verb losing its tag is a different
        finding and must not pass as this one;
      * every supplied tag is lawful under the FROZEN validator;
      * the engine's own answer is still UNTAGGED and the report still says so,
        so no reader can mistake the shell's supply for the engine's claim.
    """
    text, _seen, state, origin, entities, records = _rendered()
    material = co.diagnostic_material(state, entities, records, origin)

    require_equal(sorted(co.DIAGNOSTIC_OPS),
                  sorted(tuple(co.SERVED_DIAGNOSTICS) + tuple(co.BLOCKED_DIAGNOSTICS)),
                  "the served and blocked sets must partition the six")
    require_equal(list(co.BLOCKED_DIAGNOSTICS), ["count"],
                  "`count` is the op README-l8 §5 names, and it is the only one "
                  "this shell may report blocked without a fresh measurement")

    for op in co.SERVED_DIAGNOSTICS:
        require(op in material, "reading (B) must serve %r" % op)
        kind, support = material[op]
        require(kind in ("aggregate", "absent"),
                "%r was supplied the kind %r, which is outside §4.2.3's closed "
                "four" % (op, kind))
        require(support or kind == "absent",
                "%r was supplied an empty support under %r; §4.2.3 admits that "
                "only for `absent`" % (op, kind))
        tag = {"support": list(support), "kind": kind,
               "t_asof": max(0, state.next_t - 1)}
        ok, why = validate_provenance(tag, state.next_t - 1)
        require(ok, "the tag supplied for %r is unlawful under the FROZEN §4.2 "
                    "validator (%s)" % (op, why))
    require("count" not in material or material["count"][0] == co.BLOCKED,
            "`count` must not be supplied a tag")

    # The engine has not changed, and the report says which column is whose.
    for op in co.DIAGNOSTIC_OPS:
        answer = co.ask(state, {"op": op, "kind": co.ASSERTION_KIND, "entity": 1})
        if answer["status"] == "answer":
            require_equal(co.tag_of(answer), co.UNTAGGED,
                          "the ENGINE still answers %r untagged; if that has "
                          "changed, a frozen layer moved and this whole section "
                          "is describing something else" % op)
    require("supplied by the SHELL" in text,
            "the report must attribute the supply to the shell")
    require("tagged under reading (B)  5 of 6" in text,
            "and must state the debt it discharged: five of six, against the "
            "[L7] [DOGFOOD] zero")
    require("at [L7] [DOGFOOD]: 0 of 6" in text,
            "with the before figure beside the after one")


def trial_the_count_blocker_is_measured_rather_than_quoted():
    """The blocked row carries a number, and `--budget` moves it.

    `README-l8 §5` states the blocker structurally: `count` answers off `§5 L4`'s
    per-kind counter, which is never decremented, so its warrant includes events
    the state cannot produce. A shell that only re-printed that sentence would be
    quoting a frozen document; what it owes is the measurement on its own fuel —
    how many of the counter's warranting `t` this state can ground, at the cap the
    report is rendered at.

    The teeth are that the shortfall MOVES: at a roomy cap it is only the fired
    events the prospection tiers regenerate outside the reachable set, and under
    pressure it grows by every episode the budget took.
    """
    roomy_text, _s1, roomy, _o1, _e1, _r1 = _rendered()
    tight_text, _s2, tight, _o2, _e2, _r2 = _rendered(budget_cap=120)

    def shortfall(state):
        missing = 0
        for kind in tuple(co.DECLARED_KINDS) + (co.FIRING_KIND,):
            counted = co.ask(state, {"op": "count", "kind": kind})
            if counted["status"] != "answer":
                continue
            reach = co.ask(state, {"op": "census", "of": "kind", "kind": kind})
            held = reach["value"] if reach["status"] == "answer" else 0
            missing += counted["value"] - held
        return missing

    loose_gap = shortfall(roomy)
    tight_gap = shortfall(tight)
    require(tight_gap > loose_gap,
            "the shortfall must GROW under pressure (%d at the roomy cap, %d at "
            "120); a number that did not move would not be a measurement"
            % (loose_gap, tight_gap))
    for text in (roomy_text, tight_text):
        require("t of its warrant this state cannot ground" in text,
                "the blocked row must print the shortfall per kind")
        require("THE BLOCKER IS A CLASS AND NOT AN OP" in text,
                "and must record the finding it points at, for a future ruling")
        require("§9.2 forbids" in text,
                "including the one option that is forbidden, named and refused "
                "rather than left as an obvious fix")


# ---- 6. the warrant of a self-descriptive number -----------------------------

def trial_a_self_description_is_earned_and_a_composed_item_still_is_not():
    """`README-l8 §1.4` against `README-l6 §4`, kept apart on purpose.

    A census answer carries `generated` lineage, exactly as a composed item does,
    and its `CERTAIN` means something entirely different: the engine answers only
    where its own state determines the answer, so the number is a consequence it
    computed. Filing it under `README-l6 §4`'s residual would understate the
    engine; filing an ordinary composed item as earned would overstate it. The
    surface separates them and this trial holds both directions.

    **Note added 2026-08-10 (`[L9] [DOGFOOD]`).** The class gains exactly one
    member and the trial checks that it gains exactly one: an EMISSION's
    `CERTAIN` is earned by `README-l9 §1.4`, which is `README-l8 §1.4`'s sentence
    one layer on — the engine emits only where its own state determines the
    specification. The ledger diagnostic `birth` is deliberately NOT in the class
    and is asserted out of it, because it answers for every state there is and a
    number nothing could have moved is a fall-through however useful it is.
    """
    require_equal(co.warrant_of(co.CENSUS_OP, None, co.GENERATED), co.DETERMINED,
                  "a census answer's ‰ is EARNED, not a fall-through")
    require_equal(co.warrant_of(co.DESCRIPTION_OP, None, co.GENERATED),
                  co.DETERMINED, "and so is the ledger diagnostic's")
    require_equal(co.warrant_of(co.EMIT_OP, None, co.GENERATED), co.DETERMINED,
                  "and so is an EMISSION's (README-l9 §1.4)")
    require_equal(co.warrant_of(co.BIRTH_OP, None, None), co.NO_MODEL,
                  "but the birth LEDGER's is not: it answers for every state "
                  "there is, so nothing could have moved its number")
    require_equal(co.warrant_of("generate", None, co.GENERATED), co.NO_CHAIN,
                  "a COMPOSED item is still README-l6 §4's residual and must not "
                  "be promoted to an earned certainty by the layer above it")
    require_equal(co.warrant_of("current", "layer"), co.NOT_SET_ONCE,
                  "and an ordinary key is still a fall-through")

    text, seen, _state, _o, _e, _r = _rendered()
    earned = [row for row in seen
              if row["status"] == "answer" and row["warrant"] == co.DETERMINED]
    require(earned, "the report must have rendered self-descriptive answers")
    for row in earned:
        require(row["op"] in co.EARNED_OPS,
                "%r was filed as earned and is neither a self-description nor an "
                "emission" % row["op"])
    require(any(row["op"] == co.EMIT_OP for row in earned),
            "and the emission must actually be among them, or the widening above "
            "is a claim about a branch the report never reaches")
    require("NOT ONE ‰ ABOVE IS MEASURED" in text,
            "the L6 residual is unchanged: no key of this reading is set-once")
    require("ARE EARNED, WHICH WAS NEW AT LAYER 8" in text,
            "and the new warrant must be named rather than folded into the old "
            "ones, because it is the only ‰ this surface prints that the engine "
            "computed a reason for")


# ---- 7. the committed store (read-only) --------------------------------------

def trial_the_committed_stores_self_description_is_grounded_and_its_ledger_closed():
    """This project's own history, described by the engine that holds it.

    The mandatory `[L8] [DOGFOOD]` measurement asserted rather than only written
    down, and it is three claims at once:

      * the census GROUNDS most of its declared class and every grounded row
        carries a lawful reading-(B) tag with `generated` lineage;
      * the weight alphabet is a SINGLETON, so not one abstention on this fuel is
        the forcing region — `FIELD.md` (2026-08-09) carries the census;
      * the prospective ledger has closed THREE times and every take-back is
        readable byte-exact and tagged `recall`, because nothing regenerates a
        fired intention's episode once its pending entry is gone.

    If any becomes false — the reading gains a grammar weight, the shell starts
    writing derivations back, a promise stops coming back — this trial is where
    the file says so.
    """
    path = st.default_store_path()
    if not os.path.isfile(path):
        skip("no committed dogfood store yet (%s)" % st.display_path(path))
    state = st.load(path)
    records = ledger.read_range(state, 0, state.next_t - 1)
    derived, origin, _sessions, entities, refused = co.derive(records)
    require(refused is None, "the committed store must fold inside the derived cap")

    require_equal(derived.described, (),
                  "the self-description ledger must be empty on the committed "
                  "store: nothing derived is ever written back")
    require_equal(list(l8.weight_alphabet(l8.reachable(derived))), [1],
                  "the committed store's weight alphabet must be a singleton, so "
                  "the forcing region is unreachable on this fuel by arithmetic")

    rows, ledger_answer = co.self_description(derived, entities)
    grounded = [(label, a) for label, _s, a in rows if a["status"] == "answer"]
    require(len(grounded) > len(rows) // 2,
            "the census grounds %d of %d declared questions; a store that could "
            "answer fewer than half of them would be describing its reading and "
            "not its state" % (len(grounded), len(rows)))
    for label, answer in grounded:
        require_equal(answer["lineage"], co.GENERATED,
                      "%s must carry `generated` lineage (R9 clause 5)" % label)
        ok, why = validate_provenance(answer["provenance"], derived.next_t - 1)
        require(ok, "%s carries an unlawful §4.2 tag (%s)" % (label, why))
    require_equal(co.tag_of(ledger_answer), "absent",
                  "and the empty ledger answers `absent` (§4.2.3's one bearer)")

    material = co.diagnostic_material(derived, entities, records, origin)
    served = sorted(op for op in co.DIAGNOSTIC_OPS
                    if op in material and material[op][0] != co.BLOCKED)
    require_equal(served, sorted(co.SERVED_DIAGNOSTICS),
                  "five of the six diagnostics must answer tagged on the "
                  "committed store, against the [L7] [DOGFOOD] zero; served: %s"
                  % served)

    entries = co.promises(derived, records, origin)
    fired = [p for p in entries if p["fired"]]
    require(len(fired) >= 3,
            "this store's prospective cycle has closed THREE times (iid 1 at "
            "[L6] [ASCEND], iid 2 at [L7] [ASCEND], iid 3 at [L8] [ASCEND]); the "
            "ledger reports %d firings" % len(fired))
    for promise in entries:
        require(promise["readable"] and promise["regenerated"],
                "iid %s's own `intend` event must come back byte-exact"
                % (promise["iid"],))
        want = "recall" if promise["fired"] else "derive"
        require_equal(promise["provenance"], want,
                      "iid %s is %s and its own event is tagged %r — a fired "
                      "promise's episode is regenerated by nothing and must be "
                      "`recall`, a pending one's is regenerated by the pending "
                      "entry and must be `derive` (README-l5 §1.3)"
                      % (promise["iid"],
                         "FIRED" if promise["fired"] else "PENDING",
                         promise["provenance"]))
