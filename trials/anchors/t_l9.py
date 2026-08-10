"""anchors/ — the Layer-9 frozen anchors (BOUNDARY.md §6 anchors, §9). The last.

Captures the exact canonical state of a fresh **birth** engine (`layer_cap = 9`)
after replaying the frozen corpora, and — the entries no earlier layer had — the
exact **emission transcript, its grounding cites and the successors it builds**
over `corpora/l9birth` at the declared fuel population and declared substrate
configuration `R10` clause 1 freezes alongside the bytes, before and after a
three-rung re-emission ladder. The expected values live in `trials/anchors/l9.json`
and are **frozen**: once set (this `ASCEND` session) an anchor's expected output
never changes.

Two kinds of entry, and the second is what an anchor is **for** at this layer.

  * **`corpora`** — `sessions`, `murk` and `l5stream` at `DEFAULT_BUDGET`. What
    they pin is a **negative**, in the shape `anchors/l6.json` began and
    `anchors/l7.json` and `anchors/l8.json` continued: every shape figure
    recorded here is **identical to `anchors/l8.json`'s own recorded figure for
    the same corpus**, which
    `trial_an_emission_free_stream_behaves_exactly_as_cap_8` asserts by reading
    the older anchor file rather than by restating its numbers. None of those
    three streams carries a successor-specification payload — a theorem
    `ops/l9/t_l9_emission.py` asserts over the whole registry — so the `born`
    ledger is empty on all of them and costs nothing. Only the `state_sha256`
    differs, in exactly two branches: the recorded `layer_cap`, and an **empty**
    `born`.

  * **`birth`** — `corpora/l9birth`, the artifact `R10` clause 1 binds both sides
    of the Layer-9 gate to, replayed at each declared fuel's own
    `budget_cap = raw_cells // 3` and asked `{"op": "emit"}` through `§7`.
    Recorded: every `BOUNDARY-HIGH.md §2.3` quantity, the eight declared
    specification fields per fuel, the varying-core bound, the conformance
    diagnostic per clause per corpus, the whole three-rung ladder with the ledger
    it leaves — **and four hashes**:

    | hash | over | why a score cannot replace it |
    |---|---|---|
    | `key_sha256` | the derivation's canonical key across all six fuels | `groundedness = 1000` is a ratio against a key; **which** key is not, and an engine whose states moved would be graded correct against a different question |
    | `emission_sha256` | `(fid, spec, codec, lineage, confidence)` | `48 of 48` says how many fields were right; it does not say **which machine** was emitted, and two different successors of the same size give one number |
    | `support_sha256` | `(fid, kind, support, t_asof)` | `R10` clause 6(a) binds `support` to the `t`s the fold reads, and a tag citing a different but equally-sized set clears every clause of clause 2 |
    | `ladder.state_sha256` | the six states after three rungs of re-emission | the `born` ledger is what `R10` clause 4 requires, and its content is not any rung's number |

    `anchors/l6.json` began this at Layer 6 — *"a score can survive a changed
    model and a trace cannot"* — and at Layer 9 it applies to a transcript whose
    subject is a machine the engine made.

## THE HASH STAGE B REFUSED TO REQUIRE, AND WHAT IT MEASURES THAT IT IS MET

`ascension/l9/t_birth.py §6` reports the Stage-A derivation key's `sha256`
`de5a7cc1…` and **does not require it of an engine**, in its own words: *requiring
it would be requiring two states to be one state, a claim `§5 L9` does not make.*
`key_sha256` below is this engine's, measured, and it **is** `de5a7cc1…`.

That is recorded as a finding and not as a vindication, because the reason it is
met is contingent and the restraint was right anyway: Layer 9 adds one field and
that field is empty on this artifact — `corpora/l9birth` carries no
specification-shaped payload — so the Layer-9 states at these caps *are* the
Layer-8 states plus an empty branch, and a derivation that reads the row tiers,
`verbatim` and the interval table sees exactly what it saw before. An artifact
whose stream **did** carry one would move this hash without anything being wrong,
which is precisely why Stage B refused to gate it. The anchor pins it as a fact
about **this** engine on **this** artifact, where an anchor's whole job is to
notice that it moved.

These are NEW anchors, deliberately separate from `anchors/l1.json` …
`anchors/l8.json`. Those record replay under `make_engine(layer_cap = 1..8)`
through their own engines and stay byte-identical forever; the capped constructor
is what keeps old anchors eternal, and each new layer records its own (`§9.2`).
There will not be a tenth.
"""

import hashlib
import json
import os

from _harness import require, require_equal
from adapters import l8, l9
from core.layers import l8_self_description as l8m
from core.layers import l9_birth as l9m
from corpora.sessions import generator as sessions_gen
from corpora.murk import generator as murk_gen
from corpora.l5stream import generator as l5stream_gen

import _l9derive as D
import _l9score

_HERE = os.path.dirname(os.path.abspath(__file__))
_ANCHOR_PATH = os.path.join(_HERE, "l9.json")
_L8_ANCHOR_PATH = os.path.join(_HERE, "l8.json")

_GENERATORS = {
    "sessions": sessions_gen,
    "murk": murk_gen,
    "l5stream": l5stream_gen,
}

# The shape fields a Layer-9 state shares with the Layer-8 state it is built on.
# Every one must equal `anchors/l8.json`'s own figure for that corpus: none of
# these three streams carries a claim about a successor, so nothing here may
# move. `described` and `described_cells` are on the list because they were
# Layer 8's OWN new field and are now shared history — the list grows by one
# entry per layer and never shrinks.
_SHARED_SHAPE = ("next_t", "episodes", "demotions", "forgotten", "occupancy",
                 "keys", "pairs", "assertions", "index_atoms", "pending",
                 "fired", "ties", "lineage", "lineage_cells", "described",
                 "described_cells")

ARTIFACT = "l9birth"

LABEL = "l9@declared"

_REPLAYS = {}
_LADDER = {}


def _load(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _sha(rows):
    blob = json.dumps(rows, ensure_ascii=False, separators=(",", ":"),
                      sort_keys=True).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def _replay_cap9(name):
    if name not in _REPLAYS:
        gen = _GENERATORS[name]
        spec = _load(_ANCHOR_PATH)["corpora"][name]
        state = l9.make_engine(9, l9.DEFAULT_BUDGET)
        for payload in gen.generate(spec["seed"], spec["n"]):
            state, t = l9.ingest(state, payload)
            require(t is not None,
                    "anchor replay hit a hard refusal — cap too small?")
        _REPLAYS[name] = state
    return _REPLAYS[name]


def _shape(state):
    return {
        "next_t": state.next_t,
        "episodes": l9.retained(state),
        "demotions": state.demotions,
        "forgotten": state.forgetting.count,
        "occupancy": state.occupancy,
        "keys": len(state.chains),
        "pairs": sum(len(per) for per in state.chains.values()),
        "assertions": sum(len(chain) for per in state.chains.values()
                          for chain in per.values()),
        "index_atoms": len(state.index),
        "pending": len(l9.pending_iids(state)),
        "fired": len(l9.fired_iids(state)),
        "ties": len(l9.ties(state)),
        "lineage": len(state.lineage),
        "lineage_cells": l9.lineage_cells(state.lineage),
        "described": len(state.described),
        "described_cells": l9.described_cells(state.described),
        "born": len(state.born),
        "born_cells": l9.born_cells(state.born),
    }


def _run():
    b = _l9score.battery()
    return b, _l9score.measure(l9, lambda cap: l9.make_engine(9, cap), b,
                               label=LABEL)


def _ladder():
    """Three rungs of the caller writing every emission back."""
    if "live" not in _LADDER:
        b, run = _run()
        live, rungs = _l9score.promotion_ladder(l9, run["states"], b)
        _LADDER["live"] = live
        _LADDER["rungs"] = rungs
    return _LADDER["live"], _LADDER["rungs"]


# ---- the construction constants ---------------------------------------------

def trial_l9_construction_constants_match_the_anchor_assumption():
    """Everything the anchors below are computed under, pinned before them."""
    anchors = _load(_ANCHOR_PATH)
    require_equal(anchors["layer"], 9, "the L9 anchor file's own layer")
    require_equal(l9.DEFAULT_BUDGET, anchors["default_budget"],
                  "L9 DEFAULT_BUDGET drifted from the frozen anchor assumption")
    require_equal(l9.SPEC_KIND, anchors["spec_kind"],
                  "the declared successor-specification payload kind drifted — "
                  "the spec-free theorem and the whole born ledger are stated "
                  "over it")
    require_equal(l9.BIRTH_ENTRY_CELLS, anchors["birth_entry_cells"],
                  "the ledger's price under rule P drifted from the figure "
                  "README-l9 §0.2 discloses by name")
    require_equal(list(l9.SPEC_FIELDS), anchors["spec_fields"],
                  "the declared specification vocabulary drifted — every "
                  "quantity below is a fold named by it")
    require_equal(dict(sorted(l9.SPEC_FIELD_TYPES.items())),
                  anchors["spec_field_types"],
                  "BIRTH_FORM's declared field types drifted, which moves the "
                  "reading the ledger marks under")
    require_equal(l9.EMIT_OP, anchors["emit_op"],
                  "the emission op drifted; BOUNDARY-HIGH.md §5.2 ratifies it as "
                  "a `query` op and the whole battery speaks it")
    require_equal(l9.BIRTH_OP, anchors["birth_op"],
                  "the ledger's diagnostic op drifted")


# ---- the corpora, and the negative they pin ---------------------------------

def trial_l9_frozen_corpus_state_hashes_are_unchanged():
    anchors = _load(_ANCHOR_PATH)
    for name, spec in sorted(anchors["corpora"].items()):
        gen = _GENERATORS[name]
        require_equal(spec["seed"], gen.SEED,
                      "%s: anchor seed != generator SEED" % (name,))
        state = _replay_cap9(name)
        got = _shape(state)
        for field, want in sorted(got.items()):
            require_equal(want, spec[field],
                          "%s: %s drifted from the L9 anchor" % (name, field))
        require_equal(l9.state_checksum(state), spec["state_sha256"],
                      "%s: canonical-state hash drifted from the frozen L9 anchor"
                      % (name,))


def trial_an_emission_free_stream_behaves_exactly_as_cap_8():
    """`README-l9 §0.1`'s zero-cost half, pinned against a file this session cannot edit.

    Layer 6 added no field. Layer 7 added one because `§7.1` makes `query` pure,
    so a lineage ledger can only be written by `ingest`. Layer 8 added one for
    the same reason and a different clause. Layer 9 adds one for the same reason
    and `R10` clause 4 — and on a stream that carries no claim about a successor
    there is nothing to record, so the ledger is empty and costs nothing.

    The strongest available form of that claim is `anchors/l6.json`'s,
    `anchors/l7.json`'s and `anchors/l8.json`'s: every shared shape figure
    recorded here must equal the figure the **frozen** `anchors/l8.json` already
    recorded for the same corpus at the same cap. Those numbers were written one
    layer ago and this session did not write them, so a Layer-9 engine that grew
    a structure, or charged for a ledger it never filled, goes red against a file
    it cannot edit (`§9.2`).

    And the canonical bodies are compared branch by branch: the Layer-9 body
    carries exactly one branch the Layer-8 body does not, and the only shared
    branch that may differ is the recorded `layer_cap`.
    """
    ours = _load(_ANCHOR_PATH)["corpora"]
    theirs = _load(_L8_ANCHOR_PATH)["corpora"]
    for name in sorted(ours):
        require(name in theirs,
                "%s is pinned at Layer 9 and not at Layer 8, so there is no "
                "frozen figure to hold this session to" % (name,))
        for field in _SHARED_SHAPE:
            require_equal(ours[name][field], theirs[name][field],
                          "%s: %s is %r at cap 9 against the FROZEN Layer-8 "
                          "anchor's %r. A stream with no successor "
                          "specification in it must reach the same state, or "
                          "Layer 9 charged for something it never used"
                          % (name, field, ours[name][field], theirs[name][field]))
        require_equal(ours[name]["born"], 0,
                      "%s: the born ledger is not empty on a stream that "
                      "carries no claim about a successor" % (name,))
        require_equal(ours[name]["born_cells"], 0,
                      "%s: the born ledger charges for an entry it never made"
                      % (name,))
        require(ours[name]["state_sha256"] != theirs[name]["state_sha256"],
                "%s: the Layer-9 and Layer-8 canonical states hash the same. "
                "They must not — the body carries a `born` branch and records a "
                "different `layer_cap` — and an identical hash would mean the "
                "snapshot is not saying which engine wrote it" % (name,))

    for name in sorted(ours):
        gen = _GENERATORS[name]
        nine = _replay_cap9(name)
        eight = l8.make_engine(8, l8.DEFAULT_BUDGET)
        for payload in gen.generate(gen.SEED, gen.N):
            eight, _t = l8.ingest(eight, payload)
        body9 = l9m._body(nine)
        body8 = l8m._body(eight)
        require_equal(sorted(set(body9) - set(body8)), ["born"],
                      "%s: the Layer-9 body adds %r beside the Layer-8 body; "
                      "Layer 9 adds exactly one branch"
                      % (name, sorted(set(body9) - set(body8))))
        require_equal(sorted(set(body8) - set(body9)), [],
                      "%s: the Layer-9 body dropped a Layer-8 branch" % (name,))
        differing = sorted(k for k in body8 if body8[k] != body9[k])
        require_equal(differing, ["layer_cap"],
                      "%s: the shared branches differ at %r. Only the recorded "
                      "layer_cap may — anything else is a Layer-9 engine "
                      "answering a Layer-8 question differently"
                      % (name, differing))


# ---- the birth transcript, its cites, and the machines it builds ------------

def trial_l9_birth_transcript_and_grounding_cites_are_unchanged():
    """The four hashes and every `BOUNDARY-HIGH.md §2.3` quantity, frozen.

    `R10` clause 2's five cells are `ascension/l9`'s to gate; what an anchor
    records is what a score cannot say — **which** key, **which** machine and
    **which** `t`s. An engine that reworked its fold and still reached
    `48 of 48` against a key it also moved would clear the gate and go red here.
    """
    anchors = _load(_ANCHOR_PATH)["birth"][ARTIFACT]
    b, run = _run()
    fig = run["figures"]

    require_equal(b["cap_divisor"], anchors["cap_divisor"],
                  "the artifact's declared substrate configuration drifted")
    require_equal(b["raw_cells"], anchors["raw_cells"], "the raw footprint moved")
    require_equal(b["n_events"], anchors["n_events"], "the stream's size moved")
    require_equal(list(b["varying_core"]), anchors["varying_core"],
                  "the declared varying core moved; R10 clause 1's theorem is "
                  "stated over exactly these fields")
    require_equal(sorted(b["behavioural"]), anchors["behavioural"],
                  "the behaviourally-exhibited fields moved")
    require_equal(sorted(b["structural"]), anchors["structural"],
                  "the structurally-exhibited fields moved")

    for name, key in (("conformance_permille", "conformance"),
                      ("groundedness_permille", "groundedness"),
                      ("lineage_permille", "lineage")):
        require_equal(fig[key], anchors[name], "%s drifted" % (key,))
    for key in ("conformance_n", "groundedness_n", "derived_n", "exhibited_n",
                "tagging", "capability", "capability_of", "answered"):
        require_equal(fig[key], anchors[key], "%s drifted" % (key,))

    theorem = _l9score.fixed_choice_bound(run["key"], b)
    require_equal(theorem["bound"], anchors["fixed_choice_bound"],
                  "the varying-core bound moved on this engine's own key")
    require_equal(theorem["numerator"], anchors["fixed_choice_numerator"],
                  "the varying-core numerator moved")

    require_equal(hashlib.sha256(D.key_bytes(run["key"]["spec"])).hexdigest(),
                  anchors["key_sha256"],
                  "the derivation's key over this engine's six states moved. "
                  "ascension/l9 §6 REPORTS the Stage-A figure and does not "
                  "require it; an anchor's job is to notice that this one moved")

    emission_rows, support_rows = [], []
    for fuel in b["fuels"]:
        fid = fuel["fid"]
        answer = run["answers"][fid]
        spec, codec = answer["value"]["spec"], answer["value"]["codec"]
        tag = answer["provenance"]
        want = None
        for row in anchors["fuels"]:
            if row["fid"] == fid:
                want = row
        require(want is not None, "fuel %d is not in the anchor" % (fid,))

        for field in ("reach", "entities", "header", "kinds", "weights", "keys",
                      "mean_cost_pm"):
            require_equal(spec[field], want[field],
                          "fuel %d: the emitted %r moved" % (fid, field))
        require_equal({k: list(v) for k, v in sorted(spec["shapes"].items())},
                      want["shapes"],
                      "fuel %d: the emitted row codec moved" % (fid,))
        require_equal(list(codec["keys"]), want["codec_keys"],
                      "fuel %d: the emitted key table moved" % (fid,))
        require_equal(len(tag["support"]), want["support_n"],
                      "fuel %d: the support's size moved" % (fid,))
        require_equal(tag["kind"], want["tag_kind"],
                      "fuel %d: the emission's §4.2.3 kind moved" % (fid,))
        require_equal(tag["t_asof"], want["t_asof"],
                      "fuel %d: t_asof moved" % (fid,))
        require_equal(answer["confidence"], want["confidence"],
                      "fuel %d: the emission's confidence moved. R10 clause 2 "
                      "gates no value and this anchor pins what THIS engine "
                      "said, which is the difference between a threshold and a "
                      "record" % (fid,))
        require_equal(answer["lineage"], want["lineage"],
                      "fuel %d: the emission's lineage moved" % (fid,))

        budget = run["budgets"][fid]
        for field in ("occupancy", "peak", "next_t", "refused", "B"):
            require_equal(budget[field], want[field],
                          "fuel %d: %s moved" % (fid, field))
        slot = fig["per_fuel"][fid]
        for field in ("derived", "exhibited", "both"):
            require_equal(slot[field], want[field],
                          "fuel %d: the %r half of groundedness moved"
                          % (fid, field))

        for detail in fig["conform_details"][fid]:
            row = [detail.get("F"), detail.get("C"), detail.get("B"),
                   detail.get("refused"), detail["round_trip"]]
            require_equal(row, want["conformance"][detail["clause"]],
                          "fuel %d: the %r conformance clause moved. R10 clause "
                          "3 pays for the weaker sentence with this diagnostic, "
                          "so a diagnostic that drifts is the payment failing"
                          % (fid, detail["clause"]))

        emission_rows.append([fid, json.dumps(spec, sort_keys=True,
                                              separators=(",", ":")),
                              json.dumps(codec, sort_keys=True,
                                         separators=(",", ":")),
                              answer["lineage"], answer["confidence"]])
        support_rows.append([fid, tag["kind"], list(tag["support"]),
                             tag["t_asof"]])

    require_equal(_sha(emission_rows), anchors["emission_sha256"],
                  "the emission transcript moved. `48 of 48` says how many "
                  "declared fields were right; it does not say WHICH MACHINE was "
                  "emitted, and two different successors of the same size give "
                  "one number")
    require_equal(_sha(support_rows), anchors["support_sha256"],
                  "the grounding cites moved. R10 clause 6(a) binds an "
                  "emission's support to the t's its fold reads, and a tag "
                  "citing a different but equally-sized set clears every clause "
                  "of clause 2")


# ---- the ladder, and the ledger it leaves -----------------------------------

def trial_l9_re_emission_ladder_and_its_ledger_are_unchanged():
    """`R10` clause 4's ledger, three rungs deep, pinned as content and not as a count.

    `ascension/l9` gates `promotion = 0` at every rung and `strain/l9` measures
    the ledger under pressure. What the anchor adds is the thing neither says: the
    exact state the ladder leaves. `promotion = 0` is satisfied by six different
    ledgers and by an engine that stopped emitting; the hash is satisfied by one.
    """
    anchors = _load(_ANCHOR_PATH)["birth"][ARTIFACT]["ladder"]
    live, rungs = _ladder()

    got = [[r["depth"], r["written"], r["promotion"], r["still_generated"]]
           for r in rungs]
    require_equal(got, anchors["rungs"],
                  "the re-emission ladder moved: %r against the frozen %r"
                  % (got, anchors["rungs"]))
    for fid in sorted(live):
        require_equal(len(live[fid].born), anchors["born"][str(fid)],
                      "fuel %d: the born ledger's size after three rungs moved"
                      % (fid,))
        require_equal(l9.born_cells(live[fid].born),
                      anchors["born_cells"][str(fid)],
                      "fuel %d: the ledger's price after three rungs moved"
                      % (fid,))
        require_equal(l9.born_held(live[fid]), anchors["held"][str(fid)],
                      "fuel %d: how many marked events the store can still SHOW "
                      "moved" % (fid,))
    require_equal(_sha([[fid, l9.state_checksum(live[fid])]
                        for fid in sorted(live)]),
                  anchors["state_sha256"],
                  "the state after three rungs of re-emission moved. The ledger "
                  "is what R10 clause 4 requires and its content is not any "
                  "rung's number")


# ---- the round trip, the ledger included ------------------------------------

def trial_l9_anchor_state_snapshot_round_trips_the_ledger_included():
    """`§5 L1`'s round trip, over the one field Layer 9 adds.

    A Layer-9 state restored from its snapshot must answer identically **and**
    hold the same `born` ledger, because a restored state that forgot which of
    its events are claims about a successor is exactly how `R10` clause 4's reach
    for `promotion = 0` breaks — the same sentence `anchors/l8.json` records for
    `described` and `anchors/l7.json` for `lineage`.
    """
    live, _rungs = _ladder()
    for fid in sorted(live):
        state = live[fid]
        blob = l9.snapshot(state)
        back = l9.restore(blob)
        require_equal(l9.snapshot(back), blob,
                      "fuel %d: the snapshot round trip is not byte-identical"
                      % (fid,))
        require_equal(back.born, state.born,
                      "fuel %d: the born ledger did not survive `restore`"
                      % (fid,))
        require_equal(l9.accounted_occupancy(back), state.occupancy,
                      "fuel %d: the restored occupancy does not reconcile with "
                      "the accounted cost, ledger included" % (fid,))
        require_equal(json.dumps(l9.query(back, {"op": l9.EMIT_OP}),
                                 sort_keys=True, separators=(",", ":")),
                      json.dumps(l9.query(state, {"op": l9.EMIT_OP}),
                                 sort_keys=True, separators=(",", ":")),
                      "fuel %d: a state that came off disk emits a different "
                      "successor" % (fid,))

    for name in sorted(_load(_ANCHOR_PATH)["corpora"]):
        state = _replay_cap9(name)
        require_equal(l9.state_checksum(l9.restore(l9.snapshot(state))),
                      l9.state_checksum(state),
                      "%s: the canonical state does not survive its own "
                      "snapshot" % (name,))


# ---- the older anchors ------------------------------------------------------

def trial_older_anchors_are_untouched_by_l9():
    """`§9.2`: extending anchors is allowed, editing one is not. The last check of it.

    Every earlier anchor file must still be exactly what its own session wrote,
    and every earlier engine must still answer through its own adapter — which is
    what `make_engine(layer_cap)` exists for and what makes an anchor eternal.
    Asserted by replaying the Layer-8 anchor's own corpora through
    `adapters/l8.py` and comparing against `anchors/l8.json`, a file this session
    did not write.
    """
    for layer in range(1, 9):
        path = os.path.join(_HERE, "l%d.json" % (layer,))
        require(os.path.exists(path),
                "anchors/l%d.json is gone — an anchor is never removed (§9.2)"
                % (layer,))
        require_equal(_load(path)["layer"], layer,
                      "anchors/l%d.json no longer declares its own layer"
                      % (layer,))

    eight = _load(_L8_ANCHOR_PATH)
    for name, spec in sorted(eight["corpora"].items()):
        gen = _GENERATORS[name]
        state = l8.make_engine(8, l8.DEFAULT_BUDGET)
        for payload in gen.generate(spec["seed"], spec["n"]):
            state, t = l8.ingest(state, payload)
            require(t is not None, "%s: the Layer-8 replay refused" % (name,))
        require_equal(l8.state_checksum(state), spec["state_sha256"],
                      "%s: the FROZEN Layer-8 anchor no longer holds through "
                      "adapters/l8.py. A Layer-9 engine that reached into a "
                      "lower layer would show here first" % (name,))
    require_equal(l8.LAYER, 8,
                  "the Layer-8 engine no longer declares its own layer")
    require_equal(l9.LAYER, 9,
                  "the Layer-9 engine no longer declares its own layer")
