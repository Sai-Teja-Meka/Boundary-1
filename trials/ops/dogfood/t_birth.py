"""ops/dogfood — the birth surface (`shell/dogfood/consolidate.py`, `[L9]`).

`[L9] [DOGFOOD]`, and it is the last of these files: `§5`'s ladder has nine rows.
The store's derived view now replays through `core/layers/l9_birth.py`, and the
upgrade is that the report renders **the Layer-1 engine this store's own state
specifies** — the emission as the Answer it is, the ledger as the untagged row it
is, the declared reading's cost to the child measured rather than restated, and a
census that scores a prediction somebody else made before the measurement
existed. `§7.1`'s three verbs are unchanged and no new one is added
(`BOUNDARY-HIGH.md §5.2`, the fifth application of `R6` clause 2's argument).

These trials hold the surface to seven things:

  * the upgrade is **zero-cost on this fuel, and the cause is a REPEAT** — the
    fourth zero-state in a row, kept empty by the same `[L4]` refusal that keeps
    the third one empty, so the derived body differs from the Layer-8 body in
    exactly two branches;
  * **the emission is tagged and the ledger is not, and both directions are
    pinned.** `R10` clause 6(a) takes reading (B) on an EMISSION and for nothing
    else, so a surface that tagged the ledger would be taking a reading no ruling
    gave and one that dropped the emission's tag would be losing one that was;
  * **the declared reading's cost to the CHILD is measured from outside the
    engine** — the kinds `read(t)` still returns byte-exact that the successor's
    own `shapes` cannot code are exactly the kinds living only in the Layer-5
    prospection tiers, which is `R10` clause 5's recorded consequence arriving on
    this store;
  * **the census is not vacuous**, and that is asserted in BOTH directions on
    fixtures: on a state that reaches nothing the same surface scores the
    prediction CONFIRMED because the reading cannot emit, on a fuel population
    whose specifications collapse it scores it CONFIRMED because the bound meets
    the gate, and on this reading's own population it scores it REFUTED. A census
    that could only ever return one verdict would be reporting its own shape;
  * **the census's denominators come off the ENGINE**, never off a literal, so a
    declared field this engine stopped folding would go red rather than silently
    shrink the arithmetic;
  * **the section prints the sentences the clauses oblige it to print** — the
    view's price, the ledger's restraint, clause 5's attribution and a verdict —
    because those are the sentences a surface drops first and the ones a reader
    of the number cannot reconstruct;
  * the **committed store's own ledger is CLOSED** — every declared intention
    fired, none pending, each take-back byte-exact — with `R6` clause 2 restated
    as an identity rather than a count, for `t_birth_promise.py`'s reason.

The committed store is only ever read. Every trial that writes uses an in-memory
derived state.
"""

import os

from _harness import require, require_equal, skip

from laws.t_provenance_schema import validate_provenance

from core.serialize import decode, encode
from core.layers import l2_recall as ledger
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
    _summary("DOGFOOD", "[L9] [DOGFOOD] first-run <suite: 105/105 green>"),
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


def _committed():
    path = st.default_store_path()
    if not os.path.isfile(path):
        skip("no committed dogfood store yet (%s)" % st.display_path(path))
    state = st.load(path)
    return state, ledger.read_range(state, 0, state.next_t - 1)


# ---- 1. the fourth zero-state, and the first whose cause is a repeat ---------

def trial_layer_9_costs_this_store_nothing_and_the_cause_is_the_same_refusal():
    """`README-l9 §0.2`'s one field, empty here — and empty for an OLD reason.

    `L9State` adds exactly one field: `born`, the ascending logical times at
    which a CLAIM ABOUT A SUCCESSOR was ingested. It is the only shape available,
    because `§7.1` makes `query` pure and an engine that emits a successor
    therefore never learns that it did — what it can see is a claim arriving as
    fuel. The capability ITSELF is a view and costs nothing at any store (`R10`
    clause 6(b)); what costs is one cell per **re-ingested** claim.

    **The fourth zero-state is the first whose cause is a repeat, and that is the
    claim.** Layer 6 added no field because `§5.1 L6` said confidence comes *from
    existing state*; Layer 7 added one this reading gives nothing to record;
    Layer 8 added one the `[L4]` refusal keeps empty; and Layer 9 adds one **the
    same refusal keeps empty**. Counting to four would say less than that: one
    decision five layers old is now paying for two layers, and a store that had
    ever written its own derivations back would have been charged at both.
    """
    records = _records()
    nine, _origin, _s, entities, refused = co.derive(records)
    require(refused is None, "the default cap must admit the whole stream")
    require_equal(nine.layer_cap, l9.LAYER, "the derived replay must be Layer 9")
    require_equal(nine.born, (),
                  "the birth ledger must be empty: this shell writes no "
                  "derivation back, so no claim about a successor is ever "
                  "re-ingested and there is nothing for `born` to mark")

    eight = l8.make_engine(l8.LAYER, budget_cap=co.DERIVED_BUDGET)
    for record in records:
        for derived in co.derived_stream(record["payload"], entities):
            eight, t = l8.write(eight, derived)
            require(t is not None, "the Layer-8 control replay must not refuse")

    require_equal(nine.occupancy, eight.occupancy,
                  "the Layer-9 replay must occupy exactly what the Layer-8 replay "
                  "occupied — the 1 cell a birth entry costs would be visible here "
                  "(README-l9 §0.2 prices it under rule P)")

    body9 = decode(l9.snapshot(nine))["body"]
    body8 = decode(l8.snapshot(eight))["body"]
    require_equal(body9["born"], [], "the serialized ledger must be empty too")
    differing = sorted(k for k in set(body9) | set(body8)
                       if encode(body9.get(k)) != encode(body8.get(k)))
    require_equal(differing, ["born", "layer_cap"],
                  "a Layer-9 replay of this store must hold EXACTLY what the "
                  "Layer-8 replay held apart from the cap it records and an empty "
                  "ledger; these branches differ: %s" % differing)

    # And the engine's own diagnostic says the same thing through §7.1, which is
    # the only channel this shell is allowed to learn it from.
    answer = co.birth_ledger(nine)
    require_equal(answer["status"], "answer", "the ledger diagnostic must answer")
    require_equal(answer["value"], {"born": 0, "cells": 0, "held": 0},
                  "0 claims, 0 cells, 0 showable")


# ---- 2. the emission is tagged; the ledger is not; both are pinned -----------

def trial_the_emission_carries_reading_b_and_the_ledger_deliberately_does_not():
    """`R10` clause 6(a), in both directions, because only both are a restraint.

    The clause takes reading (B) **on an emission and for nothing else**, on
    Layer 9's own authority rather than borrowing `R9` clause 4's. Two things
    follow and a surface that did only one of them would be dishonest in a
    different direction each time:

      * an emission's Answer carries `aggregate` — a member of `§4.2.3`'s CLOSED
        four, unchanged and unextended — with `generated` lineage beside it under
        `R10` clause 4, and its support is exactly the `t`s the fold read. The
        tag is checked against the **frozen** `laws/t_provenance_schema.py`, so
        no schema form is minted (`§9.2`);
      * the ledger's own diagnostic answers UNTAGGED and the shell supplies
        nothing for it. `README-l9 §1.5` records the engine's reasoning and the
        precedent it followed — `description` is tagged because `§5 L8` makes the
        STATE its subject, `lineage` is not, and Layer 9's subject is the
        SUCCESSOR — and the shell's job here is to print `UNTAGGED` and say so,
        not to improve on it.

    The support is also checked to lie inside the reachable set, from outside the
    engine: an emission that cited a `t` its own fold could not have read would be
    a warrant for a claim nobody made.
    """
    records = _records()
    state, _origin, _s, _entities, refused = co.derive(records)
    require(refused is None, "the default cap must admit the whole stream")

    answer = co.successor(state)
    require_equal(answer["status"], "answer",
                  "this fuel reaches events, so the state determines a "
                  "specification and §7.3's abstention is not the right answer")
    require_equal(co.tag_of(answer), "aggregate",
                  "R10 clause 6(a)'s reading (B) under §4.2.3's closed kind")
    require_equal(answer["lineage"], co.GENERATED,
                  "an emission IS generated (R10 clause 4), which is what §5 L7's "
                  "promotion = 0 reaches")
    ok, why = validate_provenance(answer["provenance"], state.next_t - 1)
    require(ok, "the emission carries an unlawful §4.2 tag (%s)" % why)

    reach = set(l8.reachable(state))
    support = set(co.support_of(answer))
    require(support <= reach,
            "the emission cites %d t outside the reachable set its own fold "
            "reads; a warrant wider than the fold is a claim nobody made"
            % len(support - reach))
    require_equal(len(support), answer["value"]["spec"]["reach"],
                  "and the support's size must be the `reach` the specification "
                  "declares — one fold, one number, or the certificate is about a "
                  "different state than the citation is")

    value = answer["value"]
    require_equal(sorted(value), ["codec", "spec"],
                  "the value is a PAIR: grading only the spec would make loyalty "
                  "automatic and grading only the codec would make a "
                  "misdescription invisible (R10 clause 2's two-sidedness)")
    require_equal(sorted(value["spec"]), sorted(l9.SPEC_FIELDS),
                  "and the specification declares the engine's own eight fields")
    require_equal(encode(value["codec"]), encode(l9.codec_for(value["spec"])),
                  "this store is a LOYAL emitter: what it says its successor is "
                  "and what its successor runs are the same content")

    ledger_answer = co.birth_ledger(state)
    require_equal(ledger_answer["status"], "answer", "the ledger must answer")
    require_equal(co.tag_of(ledger_answer), co.UNTAGGED,
                  "the ledger's diagnostic is UNTAGGED, and the surface prints "
                  "that rather than laundering it into a kind")
    require_equal(co.supply_class(co.BIRTH_OP, co.UNTAGGED), co.RESERVED,
                  "and the shell supplies NOTHING for it: R10 clause 6(a) takes "
                  "reading (B) on an emission and for nothing else, so a `(B)` "
                  "tag here would be a reading no ruling gave. RESERVED and "
                  "BLOCKED are different words because `may not` and `cannot` are "
                  "different facts about a surface")
    require(co.BIRTH_OP not in co.DIAGNOSTIC_OPS,
            "and the six R9 clause 4 named are still the six — a Layer-9 session "
            "may not grow that class by adding its own op to it")


# ---- 3. what the declared reading costs the CHILD ---------------------------

def trial_the_declared_reading_costs_the_child_exactly_the_prospection_tiers():
    """`R10` clause 5's recorded consequence, measured from outside the engine.

    The clause rules that where two lawful readings of one state disagree about
    the same question an engine may not silently pick one — either the artifact
    declares the reading or the answer abstains — and the reading is declared:
    the fold spans the Layer-4 row tiers, `verbatim` and the interval table, and
    **never** the Layer-5 prospection tiers. Then it records what that costs:
    *a successor built from this self-model has no codec for a kind its parent can
    still return byte-exact.*

    On `corpora/l9birth` the kind is `intend`; on this store it is the FIRED
    events, because a kept promise's firing is regenerated from the fired ledger
    and a pending intention's event from the pending entry. Either way the claim
    is the same one and it is checked as a SET EQUALITY rather than as a count:
    the kinds the child cannot code are exactly the kinds `read(t)` can show and
    `reachable` cannot see. A store where the two sets came apart would mean the
    fold and the codec had stopped agreeing about which reading was declared.
    """
    records = _records()
    state, _origin, _s, _entities, refused = co.derive(records)
    require(refused is None, "the default cap must admit the whole stream")
    answer = co.successor(state)
    require_equal(answer["status"], "answer", "this fuel must emit")
    spec = answer["value"]["spec"]

    blind = co.successor_blind_kinds(state, spec)

    reach = l8.reachable(state)
    divergent = {}
    for t in range(state.next_t):
        if t in reach:
            continue
        shown = l9.read(state, t)
        if shown is None:
            continue
        kind = shown["payload"].get("kind")
        if isinstance(kind, str):
            divergent[kind] = divergent.get(kind, 0) + 1

    require_equal(sorted(blind), sorted(divergent),
                  "the kinds the successor cannot code (%s) must be exactly the "
                  "kinds read(t) shows and the declared fold does not reach (%s)"
                  % (sorted(blind), sorted(divergent)))
    for kind in blind:
        require(kind not in spec["shapes"],
                "%r is in the successor's own `shapes`, so it is not blind after "
                "all and the measurement above is describing something else"
                % (kind,))
    for kind in spec["shapes"]:
        require(kind not in divergent,
                "%r is coded by the successor AND lives outside the declared "
                "fold, which would mean the specification read a tier its own "
                "declaration says it does not span" % (kind,))


# ---- 4. the census is not vacuous, and both directions are exhibited ---------

def _fuels_from(payloads, cuts, budget_cap):
    """`[(n, Answer)]` — an emission at each cut of a raw payload stream.

    Deliberately NOT built through `co.successor_fuels`, which reads the shell's
    own session grammar: what has to be exercised here is the SCORING, on fuel
    populations this reading cannot produce and a future one might.
    """
    state = l9.make_engine(l9.LAYER, budget_cap=budget_cap)
    out = []
    for i, payload in enumerate(payloads, 1):
        state, t = l9.write(state, payload)
        require(t is not None, "the fixture's cap must admit its own stream")
        if i in cuts:
            out.append((i, l9.query(state, {"op": "emit"})))
    return out


def trial_the_census_scores_the_prediction_and_could_have_scored_it_the_other_way():
    """The mandatory `[L9]` measurement, and the one thing that makes it worth a row.

    The post-L8 `PULSE` proposed THE NARROWING PATTERN as a catalog entry over
    Layers 6, 7 and 8 — *each individually correct, each a property of the READING
    and not of the layer* — and staked a **testable fourth instance** on this
    layer: *"at Layer 9 the same shape reads `the reading cannot emit`."* The
    surface scores it. A census that could only ever return one verdict would be
    reporting its own shape, so this trial exhibits **all three** outcomes on the
    same scoring functions and the real engine:

      * a state that reaches nothing ABSTAINS, so the prediction is CONFIRMED in
        its own words. `README-l9 §4.2`: a specification over nothing has no mean
        cost to state, and `§4.2.3` admits an empty support only for `absent`,
        which an emission is not;
      * a fuel population whose specifications COLLAPSE onto one scores the
        prediction CONFIRMED the other way — every fuel emits and a
        fuel-independent emitter reaches the gate exactly, which is
        `README-l9 §3`'s *"a gate that had quietly stopped discriminating"*;
      * this reading's own population SEPARATES, and the verdict is REFUTED.

    The collapse fixture is a steady state and not a contrivance: an identical
    payload written past a cap the budget binds evicts one event per write, so
    `reach` and every other declared field stop moving. That is precisely the
    shape a fuel-independent emitter needs, and it is reachable by an ordinary
    engine under ordinary pressure.
    """
    # (a) the reading cannot emit — the prediction's own words.
    empty = l9.make_engine(l9.LAYER, budget_cap=1000)
    silent = [(1, l9.query(empty, {"op": "emit"}))]
    require_equal(silent[0][1]["status"], "abstain",
                  "a state that reaches nothing determines no specification")
    verdict, _why = co.birth_census(silent, co.fuel_independent_bound(silent))
    require_equal(verdict, "CONFIRMED",
                  "a population that cannot emit is the fourth instance in the "
                  "prediction's own words, and the surface must say so")

    # (b) every fuel emits and they all emit THE SAME specification.
    flat = _fuels_from([{"kind": "note", "entity": 1, "text": "x"}] * 60,
                       {20, 28, 36, 44, 52, 60}, budget_cap=60)
    require(all(a["status"] == "answer" for _n, a in flat),
            "the collapse fixture must EMIT at every fuel, or it is exhibiting "
            "case (a) again under another name")
    collapsed = co.fuel_independent_bound(flat)
    require_equal(collapsed["distinct"], 1,
                  "the fixture must collapse onto ONE specification; it holds %d"
                  % collapsed["distinct"])
    require_equal(collapsed["permille"], co.CERTAIN,
                  "so a fuel-independent emitter reaches the gate exactly, and "
                  "the discriminating cell has stopped discriminating")
    verdict, _why = co.birth_census(flat, collapsed)
    require_equal(verdict, "CONFIRMED",
                  "which is the fourth instance arriving the OTHER way — the "
                  "discriminating branch unreachable rather than absent")

    # (c) this reading's own fuel population, scored.
    fuels, refused = co.successor_fuels(_records())
    require(refused is None, "the fixture stream must fold inside the derived cap")
    require(fuels, "the declared population must not be empty")
    bound = co.fuel_independent_bound(fuels)
    require(all(a["status"] == "answer" for _n, a in fuels),
            "every declared fuel must emit under this reading")
    require_equal(bound["distinct"], bound["k"],
                  "and the specifications must be PAIRWISE DISTINCT — R10 clause "
                  "1's theorem, recomputed on the key this reading induces")
    require(bound["permille"] < co.CERTAIN,
            "so a fuel-independent emitter is bounded strictly below the gate; "
            "measured %d‰" % bound["permille"])
    verdict, _why = co.birth_census(fuels, bound)
    require_equal(verdict, "REFUTED",
                  "the reading CAN emit and its emissions depend on its fuel, so "
                  "the pattern's predicted fourth instance is refuted. A "
                  "confirmed instance and a refuted one are equally findings and "
                  "this trial is indifferent between them — what it will not "
                  "allow is a census that cannot tell them apart")


def trial_the_censuss_denominators_come_off_the_engine_and_not_off_a_literal():
    """The arithmetic must be about THIS engine's vocabulary, not a copied one.

    `R10` clause 1's bound is `S·K` cells over `S` declared fields and `K` fuels.
    A shell that typed `8` and `48` would report a number that stayed the same
    while the thing it described moved — the drift `ops/l4`–`ops/l8` each guard
    against with the same discipline. So `SPEC_FIELDS` is read off the engine, the
    varying core is checked to be a subset of it, and the denominator is
    recomputed from both.
    """
    require_equal(list(co.SPEC_FIELDS), list(l9.SPEC_FIELDS),
                  "the census's field vocabulary IS the engine's")
    require(set(co.VARYING_CORE) <= set(l9.SPEC_FIELDS),
            "the declared varying core names a field this engine does not fold: %s"
            % sorted(set(co.VARYING_CORE) - set(l9.SPEC_FIELDS)))
    require_equal(sorted(co.VARYING_CORE),
                  sorted(("keys", "header", "reach", "mean_cost_pm")),
                  "and it is R10 clause 1's four names, restated as this shell's "
                  "declared reading over its own population and claiming nothing "
                  "about corpora/l9birth")

    fuels, _refused = co.successor_fuels(_records())
    bound = co.fuel_independent_bound(fuels)
    require_equal(bound["cells"], len(l9.SPEC_FIELDS) * bound["k"],
                  "S·K, both read off what was measured")
    require_equal(bound["core_cells"], len(co.VARYING_CORE) * bound["k"],
                  "and the core's denominator likewise")
    require_equal(bound["hits"],
                  sum(best for _f, _d, best in bound["rows"]),
                  "the ceiling is the sum of the per-field modal multiplicities "
                  "and nothing else: a fuel-independent emitter emits one value "
                  "per field and scores the fuels that value happens to match")
    require(bound["hits"] >= bound["core_hits"],
            "the whole vocabulary cannot bound an emitter more tightly than a "
            "subset of it does on the same fuels")


# ---- 5. the section renders what the clauses require it to say ---------------

def trial_the_birth_section_states_the_view_cost_and_scores_the_prediction():
    """The four things `R10` obliges this section to put in front of a reader.

    Each is a clause and not a rendering preference, and each is the kind of
    sentence a surface quietly drops first: the price of the view (clause 6(b),
    which is the one claim in this ladder a run cannot break), the restraint on
    the ledger's tag (clause 6(a)), the declared reading's cost to the child
    (clause 5), and the prediction being scored either way.
    """
    text, seen, _state, _o, _e, _r = _rendered()
    require("birth — the Layer-1 successor" in text,
            "the report must render the birth section")
    require("NOT FALSIFIABLE BY REPLAY" in text,
            "R10 clause 6(b) rules the view sufficient and rules its price in the "
            "same sentence; a surface that printed the number and not the price "
            "would be reporting the half a reader cannot check")
    require("COMMITTED SOURCE" in text,
            "and it must say what `alone` is a property OF")
    require("takes reading (B) on an EMISSION and for nothing else" in text,
            "the ledger's UNTAGGED row must carry its reason (R10 clause 6(a))")
    require("R10 clause 5" in text,
            "and the declared reading's cost to the child must be attributed to "
            "the clause that ruled it rather than asserted")
    require("INHERITS A SELF-MODEL WITH NO ABSTENTION IN IT" in text,
            "iid 4 carried three facts README-l9 §5.1 calls a measurement a "
            "Layer-9 DOGFOOD inherits and should not re-derive; the section must "
            "show where the first of them LANDS rather than restating it")
    require("PRE-REGISTERED PREDICTION" in text,
            "the census must present itself as a prediction being scored")
    require("VERDICT" in text, "and it must state one")
    require("REFUTED" in text or "CONFIRMED" in text,
            "and the verdict must be one of the two a reader can act on")

    emitted = [row for row in seen
               if row["op"] == co.EMIT_OP and row["status"] == "answer"]
    require(len(emitted) > 1,
            "the section renders the store's own emission AND one per declared "
            "fuel, so the census cannot disagree with the view above it: the "
            "closing certainty tally counts exactly the answers that were shown")


# ---- 6. the committed store (read-only) --------------------------------------

def trial_the_committed_stores_ledger_is_closed_and_its_successor_is_grounded():
    """This project's own history, at the top of the ladder.

    Three claims, and not one of them is a figure the writing session moved by
    writing itself into the store — `ops/dogfood/t_birth_promise.py` states the
    discipline and this file keeps it:

      * the store EMITS, its emission is lawfully tagged, and its support is the
        reachable set it declares;
      * the prospective ledger is CLOSED — every declared intention has fired,
        none is pending, and every take-back comes back byte-exact tagged
        `recall`. There is no fifth arming and there will not be one: `§5`'s
        ladder has nine rows and every one of the four conditions watched for a
        layer being claimed;
      * `R6` clause 2 holds as an identity between the engine's own clock, the
        caller writes the shell handed it, and the engine's own fired ledger.
    """
    state, records = _committed()
    entities = co.project_entities(records)
    if not entities:
        skip("the committed store holds no session of any project")
    derived, origin, _sessions, _entities, refused = co.derive(records)
    require(refused is None, "the committed store must fold inside the derived cap")

    require_equal(derived.born, (),
                  "the committed store's birth ledger must be empty: nothing "
                  "derived is ever written back")
    answer = co.successor(derived)
    require_equal(answer["status"], "answer",
                  "this project's own history reaches events, so it determines a "
                  "successor")
    ok, why = validate_provenance(answer["provenance"], derived.next_t - 1)
    require(ok, "the committed store's emission carries an unlawful tag (%s)" % why)
    require_equal(co.tag_of(answer), "aggregate", "reading (B), R10 clause 6(a)")
    require_equal(answer["lineage"], co.GENERATED, "R10 clause 4")
    require_equal(len(co.support_of(answer)),
                  answer["value"]["spec"]["reach"],
                  "one fold, one number")

    entries = co.promises(derived, records, origin)
    if not entries:
        skip("the committed store has declared no intention yet")
    pending = [e for e in entries if not e["fired"]]
    require_equal(pending, [],
                  "the ledger is CLOSED and every declared intention has fired; "
                  "%d are still pending" % len(pending))
    for entry in entries:
        require(entry["readable"] and entry["regenerated"],
                "iid %s's own `intend` event must come back byte-exact"
                % (entry["iid"],))
        require_equal(entry["provenance"], "recall",
                      "and a fired promise's episode is regenerated by nothing, "
                      "so `recall` is the only honest tag it can carry")

    callers = sum(len(co.derived_stream(record["payload"], entities))
                  for record in records)
    counts = co.ask(derived, {"op": "prospection"})["value"]
    require_equal(derived.next_t - callers, len(entries),
                  "R6 clause 2 as an identity: the engine's clock assigned %d "
                  "logical times beyond the %d caller writes and the store "
                  "declared %d intentions, every one of which fired exactly once"
                  % (derived.next_t - callers, callers, len(entries)))
    require_equal(counts["fired"], len(entries),
                  "and the engine's own fired ledger is the independent witness")
    require_equal(counts["pending"], 0, "with nothing left waiting")
