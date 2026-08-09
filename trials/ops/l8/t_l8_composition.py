"""ops/l8 — the Layer-8 composition trials: one reading, the state, the price.

The Layer-8 analogue of `ops/l4/t_l4_composition.py`, `ops/l5/t_l5_composition.py`,
`ops/l6` and `ops/l7/t_l7_composition.py`: what the ascension battery asserts
about a SCORE, this asserts about the ENGINE's construction, so that a change in
the design goes red even on a run where every ratified number still clears.

Five things, and the first is this project's standing discipline at every layer
that adds a reading:

1. **ONE READING, MORE THAN ONE IMPLEMENTATION.** The declared census reading is
   checked three ways — the engine's `reachable(state)` against the engine's own
   `read(t)` verb at every logical time, and both against
   `trials/_l8derive.py`'s independent reading of the **snapshot document**,
   which is the harness's and which `BOUNDARY-HIGH.md §3` forbids to import the
   engine. A divergence there moves an ANSWER and not merely an availability.
   And `describes_state` — `DESCRIPTION_FORM` made mechanical — is checked
   against this file's own copy over every payload of every frozen corpus and
   over a declared cross-section of near-misses.
2. **THE CENSUS-FREE THEOREM.** No frozen corpus carries a self-descriptive
   payload, asserted over the registry's own bytes rather than over a list, in
   the shape `ascension/l5`'s intention-free theorem established: a corpus frozen
   later that DID carry one goes red here rather than surfacing as a drifted
   anchor hash.
3. **THE STATE IS LAYER 7 PLUS ONE BRANCH AND NO MORE**, and where there is
   nothing to record it costs nothing — the `README-l7 §0` property restated one
   layer up, and what `anchors/l8.json`'s `corpora` entries pin as a negative.
4. **THE PRICE UNDER RULE P** (`R4` clause 3): the engine's own accounting of the
   ledger equals the grammar atoms its serialized state carries for it.
5. **THE LEDGER IS OUTSIDE EVERY EVICTION PHASE**, measured where the episodic
   tier is visibly giving way — and the RESERVE that makes that survivable is
   measured with it, because a first draft of the engine refused a transition
   eviction could have afforded.

No gate constant is declared here and none is imported for a threshold: `§5`
states no Layer-8 number at all, `R9`'s Enforcement puts the six in
`trials/_l8tasks.py`, and `ascension/l8/t_attainability.py`'s Stage-A
no-constant assertion is left standing and true over this file as well. The one
naming lesson from Stage B is honoured: a module-level name beginning `CEILING_`
is a *gate constant* to `laws/t_rulings.py` whatever it holds, so nothing here
is named that way.
"""

import json
import os

from _harness import require, require_equal

import _l8derive as D
import _l8score
from adapters import l7, l8
from core.serialize import encode


ARTIFACT = "l8describe"

# A cap under real pressure with room to spare above the two cells a claim costs,
# used by the eviction and reserve trials. It is not a gate and not a ratified
# number: it is a fixture's own pressure, read nowhere else.
FIXTURE_CAP = 400
FIXTURE_NOTES = 120

# The near-miss cross-section the declared reading must REFUSE, each one a
# payload that looks like a self-descriptive claim and is not. Declared here so
# the reading is exercised at its edges rather than only where it says yes.
NEAR_MISSES = (
    {"kind": "note", "of": "reach", "value": 3},          # wrong kind
    {"kind": "census", "of": "population", "value": 3},   # undeclared subject
    {"kind": "census", "of": "reach", "value": "3"},      # value is not an int
    {"kind": "census", "of": "reach", "value": True},     # bool is not an int
    {"kind": "census", "of": "reach"},                    # no value at all
    {"kind": "census", "of": "kind", "value": 3},         # subject field missing
    {"kind": "census", "of": "reach", "value": 3, "w": 1},  # a field it does not take
    {"kind": "census", "of": "weight", "value": 3, "w": 1, "bucket": 0},
    # THE COLLISION the reading renames around: a claim about a grammar kind
    # names its subject `of_kind`, because `kind` is the discriminator every
    # payload already carries and a claim reusing it would stop saying it was one.
    {"kind": "note", "of": "kind", "value": 3},
)


def _claim(of, value, **fields):
    payload = {"kind": l8.DESCRIPTION_KIND, "of": of, "value": value}
    payload.update(fields)
    return payload


def _declared_claims():
    """One well-formed claim per declared subject, built from the reading itself."""
    sample = {"of_kind": "note", "w": 3, "key": "hue", "min": 2, "entity": 1,
              "bucket": 0}
    out = []
    for subject, fields in sorted(l8.DESCRIPTION_FIELDS.items()):
        out.append(_claim(subject, 7, **{f: sample[f] for f in fields}))
    return out


def _run():
    b = _l8score.battery()
    return b, _l8score.measure(l8, lambda cap: l8.make_engine(8, cap), b,
                               label="l8@declared")


# ---- 1. one reading, more than one implementation ---------------------------

def trial_the_engines_reachable_set_is_its_read_verb_and_the_harnesss_reading():
    """Three implementations of *"what can this state still answer"*, one answer.

    The census is a fold over the reachable set, so a divergence here is not a
    missing availability — it is a WRONG NUMBER in every `KR` and `KL` answer at
    once, and `groundedness = 1000` would fail without saying why.

    * **the engine's `reachable(state)`** folds its own tiers once for the whole
      state: the Layer-4 row codec for `kept`/`demotable`, `verbatim` for the
      payloads no shape could express, and the interval table through the atlas
      — skipping a key whose inversion died, because that is exactly what
      `read(t)` does with it (`README-l4`'s FOLD ONLY WHAT INVERTS, read from the
      other end);
    * **the engine's `read(t)`** is `§5 L1`'s own verb, asked at every one of the
      state's logical times, which is what makes *"reachable"* a measurement
      rather than a definition — the same discipline that made `Q4` the Layer-1
      read verb at Layer 4 and `P2` at Layer 5;
    * **`_l8derive.reachable_payloads`** reads the canonical SNAPSHOT as a
      document and takes the payload from the frozen stream. It is the harness's
      reading, it may not import the engine (`BOUNDARY-HIGH.md §3`), and it is
      the one this battery's answer key is derived through.
    """
    b, run = _run()
    state = run["state"]

    reach = l8.reachable(state)
    by_verb = {}
    for t in range(state.next_t):
        event = l8.read(state, t)
        if event is not None:
            by_verb[t] = event["payload"]
    require_equal(sorted(by_verb), sorted(reach),
                  "the engine's own fold and its own `read` verb disagree about "
                  "which logical times it can still answer")
    mismatched = [t for t in sorted(reach) if by_verb[t] != reach[t]]
    require_equal(mismatched, [],
                  "the engine's fold rebuilds a payload its own `read` verb does "
                  "not: a census over that set would be counting something no "
                  "caller could ever be shown")

    derived = D.reachable_payloads(run["key"]["body"], b["stream"])
    require_equal(sorted(derived), sorted(reach),
                  "the engine's reading of its own state and the harness's "
                  "reading of its snapshot disagree — one reading, and the "
                  "harness's is the one the answer key is derived through")
    require(len(reach) > 0, "the state answers nothing, so this is vacuous")


def trial_the_declared_description_reading_agrees_with_this_trials_own_copy():
    """`DESCRIPTION_FORM` made mechanical, checked against a second implementation.

    A declared reading in the shape `ASSERTION_FORMS` (L4), `INTENTION_FORM`
    (L5), `SET_ONCE_KEYS` (L6) and `COMPOSITION_FORM` (L7) already have — a
    session declares it and an ops trial checks the declaration rather than
    trusting it. What a divergence would move is not availability but LINEAGE:
    a payload the engine failed to read as a claim about itself is one it would
    later report as observed fact, which is `R9` clause 5's whole subject.

    Exercised in both directions: every payload of every frozen corpus (where the
    honest answer is always *no*, and this trial's copy must agree that it is),
    one well-formed claim per declared subject, and a declared cross-section of
    near-misses whose refusal is the reading's edge rather than its centre.
    """
    from corpora import registry

    def independent(payload):
        if not isinstance(payload, dict):
            return False
        if payload.get("kind") != "census":
            return False
        of = payload.get("of")
        if of not in l8.DESCRIPTION_FIELDS:
            return False
        value = payload.get("value")
        if not isinstance(value, int) or isinstance(value, bool):
            return False
        expected = set(("kind", "of", "value")) | set(l8.DESCRIPTION_FIELDS[of])
        return set(payload.keys()) == expected

    checked = 0
    for payload in _declared_claims():
        require(l8.describes_state(payload),
                "the declared reading refuses a well-formed claim: %r" % (payload,))
        require(independent(payload), "this trial's own copy refuses %r" % (payload,))
        checked += 1
    for payload in NEAR_MISSES:
        require(not l8.describes_state(payload),
                "the declared reading admits %r, which is not a claim about a "
                "store under DESCRIPTION_FORM" % (payload,))
        require(not independent(payload), "this trial's copy admits %r" % (payload,))
        checked += 1

    for gen in registry.GENERATED:
        for payload in _payloads_of(gen):
            require_equal(l8.describes_state(payload), independent(payload),
                          "the two implementations of DESCRIPTION_FORM disagree "
                          "on a frozen payload: %r" % (payload,))
            checked += 1
    require(checked > 40000,
            "the reading was compared on only %d payloads, which is not the "
            "frozen stock" % (checked,))


# ---- 2. the census-free theorem ---------------------------------------------

def _payloads_of(gen):
    """Every caller payload a frozen corpus carries, JSONL or artifact object.

    The `l6battery` / `l6batteryb` / `l7compose` / `l8describe` members are single
    canonical JSON objects rather than event streams, so their payloads live under
    `stream` where they have one. Reading them as one opaque line — which the
    frozen `ascension/l5` theorem does, and correctly for its own claim — would
    make this theorem vacuous on exactly the four artifacts most likely to carry
    a census-shaped payload, so this walks into them.
    """
    for line in gen.frozen_bytes().decode("utf-8").splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        if isinstance(record, dict) and isinstance(record.get("stream"), list):
            for payload in record["stream"]:
                yield payload
        else:
            yield record


def trial_no_frozen_corpus_carries_a_self_descriptive_payload():
    """The theorem `anchors/l8.json`'s negatives rest on, asserted over bytes.

    Layer 8 adds one field and it is written by `ingest`. Every anchor this
    session records, and every inherited battery the class replays at cap 8,
    assumes the ledger is EMPTY on the corpus it replays — which is what makes
    the Layer-8 state byte-comparable with the Layer-7 state branch for branch,
    and what makes *"where there is nothing to record it costs nothing"* a
    measurement rather than a hope.

    That is a claim about frozen bytes, so it is asserted over them, in the shape
    `ascension/l5`'s intention-free theorem established: over the REGISTRY rather
    than over a list, so a corpus frozen later that did carry a census-shaped
    payload goes red **here** — and forces whoever froze it to say what it means
    for the anchors — rather than surfacing later as a drifted hash with no
    explanation attached.
    """
    from corpora import registry

    carriers = []
    checked = []
    for gen in registry.GENERATED:
        name = os.path.basename(gen.FROZEN_PATH).split(".")[0]
        total = 0
        claims = 0
        for payload in _payloads_of(gen):
            total += 1
            if l8.describes_state(payload):
                claims += 1
        require(total > 0,
                "%s yielded no payload, which would make this theorem vacuously "
                "true" % (name,))
        checked.append(name)
        if claims:
            carriers.append((name, claims))

    require_equal(carriers, [],
                  "a frozen corpus now carries a self-descriptive payload. Every "
                  "Layer-8 anchor and every inherited battery at cap 8 assumes "
                  "the ledger is empty on the stream it replays, and R9 clause 5 "
                  "makes a claim about a store something this engine MARKS — so "
                  "the two facts must be reconciled deliberately and not "
                  "discovered as a hash that moved")
    for name in ("sessions", "murk", "l5stream", "l7compose", "l8describe"):
        require(name in checked,
                "%s is replayed by a Layer-8 anchor or battery but is no longer "
                "in the registry this theorem quantifies over" % (name,))


# ---- 3. the state is Layer 7 plus one branch --------------------------------

def trial_the_layer_8_state_is_the_layer_7_state_plus_exactly_one_branch():
    """`README-l8 §0.1`: the capability is a VIEW and costs no cell.

    Two halves, and the second is the one a later session could break without
    noticing:

    * the canonical body carries exactly one branch Layer 7's does not, and it is
      `described`. A second branch would be a self-model, which
      `ATTAINABILITY.md §3.3` disclaimed and `README-l8 §0.2` discloses the
      departure from;
    * on a stream with no self-descriptive payload the branch is EMPTY, the
      engine's accounted occupancy is the Layer-7 engine's **to the cell**, and
      every other branch is byte-identical. `anchors/l8.json` pins that against
      `anchors/l7.json`'s own frozen figures — a file this session could not edit.
    """
    import core.layers.l7_generation as m7
    import core.layers.l8_self_description as m8

    _b, run = _run()
    state = run["state"]

    body8 = m8._body(state)
    body7 = m7._body(state)
    require_equal(sorted(set(body8) - set(body7)), ["described"],
                  "the Layer-8 body carries branches Layer 7's does not, beyond "
                  "the one ledger this layer adds")
    require_equal(sorted(set(body7) - set(body8)), [],
                  "the Layer-8 body has dropped a Layer-7 branch")
    for branch in sorted(body7):
        require_equal(encode(body8[branch]), encode(body7[branch]),
                      "the Layer-8 state's `%s` branch differs from the Layer-7 "
                      "reading of the same state" % (branch,))

    require_equal(state.described, (),
                  "the binding artifact's stream carries no census-shaped "
                  "payload, so the ledger must be empty on it")
    require_equal(l8.described_cells(state.described), 0,
                  "an empty ledger costs cells")
    require_equal(l8.accounted_occupancy(state), l7.accounted_occupancy(state),
                  "the Layer-8 engine's accounted occupancy on a stream with "
                  "nothing to record is not the Layer-7 engine's to the cell")
    require_equal(state.occupancy, l8.accounted_occupancy(state),
                  "the recorded occupancy and the accounted one disagree")


# ---- 4. the price, under rule P ---------------------------------------------

def trial_the_ledger_is_priced_under_rule_p_against_its_own_snapshot_atoms():
    """`R4` clause 3 — one cell, one grammar atom — checked from OUTSIDE the engine.

    `ATTAINABILITY.md §3.3` disclaimed operational bookkeeping *for a self-model*
    and was right: describing costs nothing. What it did not price is this
    ledger, which is not a self-model but a record of what the CALLER wrote back,
    and `README-l8 §0.2` discloses the departure under `R6` clause 3 with the
    number this trial enforces: **one cell an entry**, a logical time, which is
    exactly the one atom the serialized state carries per entry. The engine's own
    accounting and the atoms a reader can count are therefore the same number
    rather than merely close to it — the equality `ops/l4` and `ops/l7` each
    check for their own tier.

    It is HALF of `LINEAGE_ENTRY_CELLS`, and the missing half is a claim this
    engine declines to make: Layer 7's entry carries a rung because a
    generation's depth is derivable from its components, and a self-description
    has none (`README-l8 §2.3`).
    """
    import core.layers.l8_self_description as m8

    state = l8.new_state(8, FIXTURE_CAP)
    for i in range(FIXTURE_NOTES):
        state, _t = l8.ingest(state, {"kind": "note", "text_id": "n%03d" % (i,),
                                      "text": "body %03d" % (i,),
                                      "importance": 1})
    before = state.occupancy
    for k in range(4):
        state, t = l8.ingest(state, _claim("reach", 10 + k))
        require(t is not None,
                "the reserve did not make room for a claim at a cap where "
                "eviction plainly could: §4.1.2's refusal is for the case where "
                "no eviction frees room")

    require_equal(len(state.described), 4, "four claims, four entries")
    require_equal(l8.described_cells(state.described),
                  4 * l8.DESCRIPTION_ENTRY_CELLS, "the priced cost of four entries")

    atoms = 0
    for entry in m8._body(state)["described"]:
        require(isinstance(entry, int) and not isinstance(entry, bool),
                "a serialized ledger entry is not a logical time: %r" % (entry,))
        atoms += 1
    require_equal(atoms, l8.described_cells(state.described),
                  "the engine charges itself a different number of cells than "
                  "the grammar atoms its own snapshot carries for the ledger — "
                  "which is exactly the drift rule P exists to forbid")
    require_equal(l8.accounted_occupancy(state), state.occupancy,
                  "occupancy no longer reconciles once the ledger is non-empty")
    require(before > 0, "the fixture applied no pressure")


# ---- 5. the ledger is outside every eviction phase, and the reserve ---------

def trial_the_ledger_is_outside_every_eviction_phase_and_the_reserve_is_measured():
    """The tier that does not give way, and the tier that does.

    **An entry an engine dropped is a self-description it could promote to
    observed fact**, so an eviction path reaching this tier would be an engine
    that can be made to break `R9` clause 5's reach for `§5 L7`'s
    `promotion = 0` **by being poor**. What gives way is the episodic tier —
    exactly as at Layers 4, 5 and 7 — and this measures both halves at once on a
    fixture where the forgetting record is visibly growing.

    **And the reserve is measured with it, because a first draft did not have
    one.** That draft ran the frozen Layer-7 write at the full cap and then found
    the ledger's two cells had nowhere to go, refusing a transition eviction
    could comfortably have afforded. `[L4]`'s Stage-C lesson (`BOUNDARY.log`
    line 23) is the fix and its shape: the reserve is taken on the ONE path that
    can record a claim, never unconditionally, so an ordinary write is charged
    nothing for a tier it does not touch.
    """
    state = l8.new_state(8, FIXTURE_CAP)
    for i in range(FIXTURE_NOTES):
        state, _t = l8.ingest(state, {"kind": "note", "text_id": "n%03d" % (i,),
                                      "text": "body %03d" % (i,),
                                      "importance": 1})
    require(state.forgetting.count > 0,
            "the fixture is not under pressure, so nothing here is measured")

    lost_before = state.forgetting.count
    kept = []
    for k in range(8):
        state, t = l8.ingest(state, _claim("reach", 100 + k))
        require(t is not None, "a claim was refused where eviction had room")
        kept.append(t)
        require_equal(sorted(state.described), sorted(kept),
                      "an earlier ledger entry disappeared while later events "
                      "were being ingested — the tier is inside an eviction "
                      "phase, and a dropped entry is a self-description this "
                      "engine could promote")
        require(state.occupancy <= state.budget_cap,
                "occupancy %d exceeded the cap %d mid-stream (§4.1)"
                % (state.occupancy, state.budget_cap))

    require(state.forgetting.count > lost_before,
            "nothing was evicted while eight claims were ingested at a cap this "
            "tight, so the episodic tier was not the thing giving way")
    for t in kept:
        require(l8.description_of(state, t),
                "the ledger no longer marks t=%d" % (t,))

    # The one refusal that IS lawful: a cap too small for the entry at all.
    tiny = l8.new_state(8, l8.DESCRIPTION_ENTRY_CELLS)
    after, t = l8.ingest(tiny, _claim("reach", 1))
    require_equal(t, None,
                  "a cap of exactly the entry's own size accepted a claim; "
                  "§4.1.2 wants a deterministic refusal with `t` unspent")
    require_equal(after.next_t, tiny.next_t,
                  "the refused transition spent a logical time (§4.1.2 leaves "
                  "the state unchanged)")


# ---- the Answer surface -----------------------------------------------------

def trial_only_a_self_descriptive_answer_carries_a_tag_and_a_lineage():
    """The restraint that keeps five older scorers from seeing a field.

    `R8` clause 2 added `lineage` beside `§7.2`'s four keys and `README-l7 §1.2`
    attached it to a `generate` Answer **and to nothing else**. Layer 8 attaches
    it to `census` and `description` and to nothing else, and attaches a
    reading-(B) `provenance` with it.

    The six inherited diagnostics are asserted UNCHANGED, and that is a finding
    rather than an omission (`README-l8 §5`): `R9` clause 4 makes reading (B)
    *available* to `consolidation`, `count`, `profile`, `prospection`,
    `calibration` and `lineage` and orders it for none, and for at least one of
    them it has no honest material — `count` answers off a per-kind counter
    `§5 L4` never decrements, so the `t`s that warrant it include events the
    state cannot produce, and citing the reachable ones instead would be claiming
    a fold the engine did not perform. Pinning them here means a later session
    that closes the seam does so deliberately.
    """
    _b, run = _run()
    state = run["state"]

    census = l8.query(state, {"op": "census", "of": "reach"})
    require_equal(census["status"], "answer", "the engine cannot describe itself")
    require_equal(census["lineage"], l8.GENERATED,
                  "a self-description's item is `generated` (R9 clause 5)")
    require_equal(census["provenance"]["kind"], "aggregate",
                  "reading (B) under §4.2.3's closed vocabulary (R9 clause 4)")

    ledger = l8.query(state, {"op": "description"})
    require_equal(ledger["status"], "answer", "the ledger does not answer")
    require_equal(ledger["provenance"]["kind"], "absent",
                  "an EMPTY ledger is the one justified negative §4.2.3's single "
                  "bearer actually fits, and the engine must take it rather than "
                  "answering untagged")
    require_equal(ledger["provenance"]["support"], [],
                  "`absent` is the only kind whose support may be empty, and the "
                  "engine must not smuggle material into it")

    untagged = []
    for q in ({"op": "consolidation"}, {"op": "count", "kind": "note"},
              {"op": "profile", "entity": 1}, {"op": "prospection"},
              {"op": "calibration"}, {"op": "lineage"}):
        got = l8.query(state, q)
        if got["status"] == "answer" and got.get("provenance") is None:
            untagged.append(q["op"])
        require("lineage" not in got,
                "the Layer-7 lineage field leaked onto a %r Answer" % (q["op"],))
    require_equal(sorted(untagged),
                  ["calibration", "consolidation", "count", "lineage",
                   "profile", "prospection"],
                  "the untagged diagnostic class at cap 8 is not the six "
                  "README-l7 §5 records. An ORDINARY verb losing its tag, or one "
                  "of the six quietly gaining one, is a DIFFERENT finding and "
                  "cannot pass as this one")


def trial_the_support_is_the_narrowest_set_the_subjects_own_predicate_names():
    """Reading (B)'s citing rule, stated as a rule and measured as one.

    `R9` clause 4 rules a self-descriptive answer's `support` to be *"exactly the
    `t`s the declared derivation reads"*, and `STAGE-B.md §4` records that the
    phrase has two lawful readings the frozen procedure itself uses both of — it
    iterates the whole reachable set to evaluate a predicate fold, while a citing
    policy may lawfully cite only the members it matched. The harness therefore
    bounds rather than fixes it (`touched ⊆ support ⊆ reachable`), and this engine
    takes a rule inside that sandwich and states it:

    > **cite the narrowest set the subject's own predicate names, and the whole
    > reachable set where the subject names none.**

    So `kind`, `weight`, `key`, `entity_pairs` and `lost_kind` cite their matched
    members, and `reach`, `pairs`, `chain`, `lost`, `lost_at` and the two
    `lost_weight` subjects cite the reachable set — which for `chain` and `pairs`
    is not a fallback but the accurate claim, since building the chain-length map
    reads every reachable event before any of them is filtered.
    """
    b, run = _run()
    by_qid = {e["qid"]: e["q"] for e in b["records"]}
    reach = run["key"]["reach"]

    narrowed = whole = 0
    for qid, ans in sorted(run["answers"].items()):
        if ans["status"] != "answer":
            continue
        q = by_qid[qid]
        support = ans["provenance"]["support"]
        lower, upper = _l8score.support_material(q, reach)
        require(set(support) <= set(upper),
                "query %d cites a t its own state cannot produce" % (qid,))
        require(set(lower) <= set(support),
                "query %d omits a t its own fold read" % (qid,))
        if q.get("of") in l8.PREDICATED_SUBJECTS:
            require_equal(sorted(support), sorted(lower),
                          "query %d names a predicate over payloads, so the "
                          "narrowest honest citation is the set it matched"
                          % (qid,))
            narrowed += 1
        else:
            require_equal(sorted(support), sorted(reach),
                          "query %d names no predicate, so its fold read the "
                          "whole reachable set and citing less would understate "
                          "what it consulted" % (qid,))
            whole += 1
    require(narrowed > 0 and whole > 0,
            "the rule was exercised in only one direction (%d narrowed, %d "
            "whole)" % (narrowed, whole))
