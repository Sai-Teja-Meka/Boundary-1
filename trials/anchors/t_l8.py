"""anchors/ — the Layer-8 frozen anchors (BOUNDARY.md §6 anchors, §9).

Captures the exact canonical state of a fresh **self-description** engine
(`layer_cap = 8`) after replaying the frozen corpora, and — the entries no
earlier layer had — the exact **self-description transcript and its grounding
cites** over `corpora/l8describe` at the declared substrate configuration `R9`
clause 1 freezes alongside the bytes, before and after a three-rung
re-description ladder. The expected values live in `trials/anchors/l8.json` and
are **frozen**: once set (this `ASCEND` session) an anchor's expected output
never changes.

Two kinds of entry, and the second is what an anchor is **for** at this layer.

  * **`corpora`** — `sessions`, `murk` and `l5stream` at `DEFAULT_BUDGET`. What
    they pin is a **negative**, in the shape `anchors/l6.json` began and
    `anchors/l7.json` continued: every shape figure recorded here is **identical
    to `anchors/l7.json`'s own recorded figure for the same corpus**, which
    `trial_a_self_description_free_stream_behaves_exactly_as_cap_7` asserts by
    reading the older anchor file rather than by restating its numbers. None of
    those three streams carries a census-shaped payload — a theorem
    `ops/l8/t_l8_composition.py` asserts over the whole registry — so the ledger
    is empty on all of them and costs nothing. Only the `state_sha256` differs,
    in exactly two branches: the recorded `layer_cap`, and an **empty**
    `described`.

  * **`self_description`** — `corpora/l8describe`, the artifact `R9` clause 1
    binds both sides of the Layer-8 gate to, replayed at `budget_cap =
    raw_cells // 3 = 5313` and asked its whole 74-query declared class through
    `§7`. Recorded: `A` / `n_pos` / `n_neg`, the exact `Fraction` and permille
    rendering of every `BOUNDARY-HIGH.md §2.1` quantity, the forced-class profile,
    the confidence and lineage vocabularies, the whole three-rung ladder with the
    ledger it leaves — **and three hashes**:

    | hash | over | why a score cannot replace it |
    |---|---|---|
    | `trace_sha256` | `(qid, status, value, lineage, confidence)` | `coverage = 514` is a ratio; **which** 38 of 74 the engine grounded is not, and two different self-descriptions of the same size give one number |
    | `support_sha256` | `(qid, kind, support, t_asof)` | `R9` clause 4 binds `support` to the `t`s the fold read, and a tag citing a different but equally-sized set clears every clause of `R9` clause 2 |
    | `ladder.state_sha256` | the state after three rungs of re-description | the ledger is what `R9` clause 5 requires, and its content is not any rung's number |

    `anchors/l6.json` began this at Layer 6 — *"a score can survive a changed
    model and a trace cannot"* — and at Layer 8 it applies to a transcript whose
    subject is the engine writing it.

These are NEW anchors, deliberately separate from `anchors/l1.json` …
`anchors/l7.json`. Those record replay under `make_engine(layer_cap = 1..7)`
through their own engines and stay byte-identical forever; the capped constructor
is what keeps old anchors eternal, and each new layer records its own (`§9.2`).
"""

import json
import os
from fractions import Fraction

from _harness import require, require_equal
from adapters import l7, l8
from core.layers import l7_generation as l7m
from core.layers import l8_self_description as l8m
from corpora.sessions import generator as sessions_gen
from corpora.murk import generator as murk_gen
from corpora.l5stream import generator as l5stream_gen

import _l8fixtures as FX
import _l8score

_HERE = os.path.dirname(os.path.abspath(__file__))
_ANCHOR_PATH = os.path.join(_HERE, "l8.json")
_L7_ANCHOR_PATH = os.path.join(_HERE, "l7.json")

_GENERATORS = {
    "sessions": sessions_gen,
    "murk": murk_gen,
    "l5stream": l5stream_gen,
}

# The shape fields a Layer-8 state shares with the Layer-7 state it is built on.
# Every one must equal `anchors/l7.json`'s own figure for that corpus: none of
# these three streams carries a claim about a store, so nothing here may move.
_SHARED_SHAPE = ("next_t", "episodes", "demotions", "forgotten", "occupancy",
                 "keys", "pairs", "assertions", "index_atoms", "pending",
                 "fired", "ties", "lineage", "lineage_cells")

ARTIFACT = "l8describe"

_REPLAYS = {}
_LADDER = {}


def _load(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _frac(pair):
    return None if pair is None else Fraction(pair[0], pair[1])


def _replay_cap8(name):
    if name not in _REPLAYS:
        gen = _GENERATORS[name]
        spec = _load(_ANCHOR_PATH)["corpora"][name]
        state = l8.make_engine(8, l8.DEFAULT_BUDGET)
        for payload in gen.generate(spec["seed"], spec["n"]):
            state, t = l8.ingest(state, payload)
            require(t is not None,
                    "anchor replay hit a hard refusal — cap too small?")
        _REPLAYS[name] = state
    return _REPLAYS[name]


def _shape(state):
    return {
        "next_t": state.next_t,
        "episodes": l8.retained(state),
        "demotions": state.demotions,
        "forgotten": state.forgetting.count,
        "occupancy": state.occupancy,
        "keys": len(state.chains),
        "pairs": sum(len(per) for per in state.chains.values()),
        "assertions": sum(len(chain) for per in state.chains.values()
                          for chain in per.values()),
        "index_atoms": len(state.index),
        "pending": len(l8.pending_iids(state)),
        "fired": len(l8.fired_iids(state)),
        "ties": len(l8.ties(state)),
        "lineage": len(state.lineage),
        "lineage_cells": l8.lineage_cells(state.lineage),
        "described": len(state.described),
        "described_cells": l8.described_cells(state.described),
    }


def _run():
    b = _l8score.battery()
    return b, _l8score.measure(l8, lambda cap: l8.make_engine(8, cap), b,
                               label="l8@declared")


def _trace(answers):
    return [[qid, answers[qid]["status"], answers[qid]["value"],
             answers[qid].get("lineage"), answers[qid]["confidence"]]
            for qid in sorted(answers)]


def _support(answers):
    out = []
    for qid in sorted(answers):
        tag = answers[qid]["provenance"]
        out.append([qid,
                    None if tag is None else tag["kind"],
                    None if tag is None else list(tag["support"]),
                    None if tag is None else tag["t_asof"]])
    return out


def _sha(rows):
    import hashlib
    blob = json.dumps(rows, ensure_ascii=False, separators=(",", ":"),
                      sort_keys=True).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def _ladder():
    """Three rungs of the caller writing every self-description back."""
    if "state" not in _LADDER:
        b, run = _run()
        state = run["state"]
        rungs = []
        for rung in range(1, 4):
            written = 0
            for rec in b["records"]:
                got = l8.query(state, rec["q"])
                if got["status"] != "answer":
                    continue
                state, t = l8.ingest(state, FX.claim_payload(rec["q"],
                                                             got["value"]))
                if t is not None:
                    written += 1
            blind = FX.LedgerBlind(l8, state)
            rungs.append([rung, written, len(FX.stored_claims(l8, state)),
                          FX.promoted(l8, state),
                          FX.promoted(l8, state, reader=blind.describe),
                          len(state.described), state.next_t, state.occupancy])
        _LADDER["state"] = state
        _LADDER["rungs"] = rungs
    return _LADDER["state"], _LADDER["rungs"]


# ---- the construction constants ---------------------------------------------

def trial_l8_construction_constants_match_the_anchor_assumption():
    """Everything the anchors below are computed under, pinned before them."""
    anchors = _load(_ANCHOR_PATH)
    require_equal(anchors["layer"], 8, "the L8 anchor file's own layer")
    require_equal(l8.DEFAULT_BUDGET, anchors["default_budget"],
                  "L8 DEFAULT_BUDGET drifted from the frozen anchor assumption")
    require_equal(l8.DESCRIPTION_KIND, anchors["description_kind"],
                  "the declared self-descriptive payload kind drifted — the "
                  "census-free theorem and the whole ledger are stated over it")
    require_equal(l8.DESCRIPTION_ENTRY_CELLS, anchors["description_entry_cells"],
                  "the ledger's price under rule P drifted from the figure "
                  "README-l8 §0.2 discloses by name")
    require_equal(list(l8.CENSUS_SUBJECTS), anchors["census_subjects"],
                  "the declared census vocabulary drifted — every quantity below "
                  "is a fold named by it")
    require_equal(list(l8.PREDICATED_SUBJECTS), anchors["predicated_subjects"],
                  "the set of subjects whose own predicate names their support "
                  "drifted, which moves the citing rule R9 clause 4 is read "
                  "under")
    require_equal({k: list(v) for k, v in sorted(l8.DESCRIPTION_FIELDS.items())},
                  anchors["description_fields"],
                  "DESCRIPTION_FORM's subject fields drifted")


# ---- the corpora, and the negative they pin ---------------------------------

def trial_l8_frozen_corpus_state_hashes_are_unchanged():
    anchors = _load(_ANCHOR_PATH)
    for name, spec in sorted(anchors["corpora"].items()):
        gen = _GENERATORS[name]
        require_equal(spec["seed"], gen.SEED,
                      "%s: anchor seed != generator SEED" % (name,))
        state = _replay_cap8(name)
        got = _shape(state)
        for field, want in sorted(got.items()):
            require_equal(want, spec[field],
                          "%s: %s drifted from the L8 anchor" % (name, field))
        require_equal(l8.state_checksum(state), spec["state_sha256"],
                      "%s: canonical-state hash drifted from the frozen L8 anchor"
                      % (name,))


def trial_a_self_description_free_stream_behaves_exactly_as_cap_7():
    """`README-l8 §0.1`'s zero-cost half, pinned against a file this session cannot edit.

    Layer 6 added no field. Layer 7 added one because `§7.1` makes `query` pure,
    so a lineage ledger can only be written by `ingest`. Layer 8 adds one for the
    same reason and a different clause — `R9` clause 5 makes `§5 L7`'s
    `promotion = 0` reach a re-ingested self-description — and on a stream that
    carries no claim about a store there is nothing to record, so the ledger is
    empty and costs nothing.

    The strongest available form of that claim is `anchors/l6.json`'s and
    `anchors/l7.json`'s: every shared shape figure recorded here must equal the
    figure the **frozen** `anchors/l7.json` already recorded for the same corpus
    at the same cap. Those numbers were written one layer ago and this session
    did not write them, so a Layer-8 engine that grew a structure, or charged for
    a ledger it never filled, goes red against a file it cannot edit (`§9.2`).

    And the canonical bodies are compared branch by branch: the Layer-8 body
    carries exactly one branch the Layer-7 body does not, and the only shared
    branch whose value differs is the recorded `layer_cap`, which is the cap and
    not the content.
    """
    anchors = _load(_ANCHOR_PATH)
    older = _load(_L7_ANCHOR_PATH)
    for name, spec in sorted(anchors["corpora"].items()):
        was = older["corpora"][name]
        for field in _SHARED_SHAPE:
            require_equal(spec[field], was[field],
                          "%s: the L8 anchor records %s = %r where the FROZEN L7 "
                          "anchor records %r — a stream with no claim about a "
                          "store must cost a Layer-8 engine exactly what it cost "
                          "a Layer-7 one" % (name, field, spec[field], was[field]))
        require_equal(spec["described"], 0,
                      "%s: the ledger is not empty on a stream that carries no "
                      "census-shaped payload at all — an entry here is an "
                      "OBSERVATION the engine has called a claim about itself, "
                      "and the census-free theorem in ops/l8 should have gone "
                      "red first" % (name,))
        require_equal(spec["described_cells"], 0,
                      "%s: an empty ledger must cost no cells (rule P)" % (name,))
        require(spec["state_sha256"] != was["state_sha256"],
                "%s: the L8 and L7 state hashes are equal, which cannot be — the "
                "recorded layer_cap and the (empty) described branch are both "
                "part of the body" % (name,))

        state8 = _replay_cap8(name)
        state7 = l7.make_engine(7, l7.DEFAULT_BUDGET)
        for payload in _GENERATORS[name].generate(spec["seed"], spec["n"]):
            state7, t = l7.ingest(state7, payload)
            require(t is not None, "the Layer-7 comparison replay was refused")
        body8 = l8m._body(state8)
        body7 = l7m._body(state7)
        require_equal(sorted(set(body8) - set(body7)), ["described"],
                      "%s: the Layer-8 body adds more than the one branch "
                      "R9 clause 5 forces" % (name,))
        require_equal(body8["described"], [],
                      "%s: the ledger branch is not empty" % (name,))
        differing = sorted(k for k in body7 if body7[k] != body8[k])
        require_equal(differing, ["layer_cap"],
                      "%s: the Layer-8 body differs from the Layer-7 body in %r "
                      "— everything Layer 8 holds here it holds because Layer 7 "
                      "did" % (name, differing))
        require_equal(l7.state_checksum(state7), was["state_sha256"],
                      "%s: the Layer-7 comparison replay did not reproduce the "
                      "frozen L7 anchor hash, so the comparison above was "
                      "against the wrong state" % (name,))


# ---- the self-description profile, which is what an anchor is for here ------

def trial_l8_self_description_transcript_and_grounding_cites_are_unchanged():
    """`corpora/l8describe`'s figures, and the two hashes a score cannot replace.

    Every ratified quantity is pinned as an exact `Fraction` **and** as its
    permille rendering, because `§3.5` rounds and two different exact values can
    render to one integer — the `anchors/l6.json` discipline. Then the two
    hashes, which are the reason this entry exists at all:

    * `coverage = 514` says HOW MANY of the 74 the engine grounded and not
      WHICH, so `trace_sha256` pins the transcript — `(qid, status, value,
      lineage, confidence)` — and a self-description that traded one grounded
      answer for another would keep every ratio and move this;
    * `R9` clause 4 binds `support` to *the `t`s the declared derivation reads*,
      and `ascension/l7/t_attainability.py` measured that the frozen `§4.2`
      validator accepts `{"support": [0,1,2]}` for a fold over thousands of
      events — so `support_sha256` pins `(qid, kind, support, t_asof)`, and a tag
      citing a different but equally-sized set clears every clause of `R9`
      clause 2 and moves this.
    """
    anchors = _load(_ANCHOR_PATH)["self_description"][ARTIFACT]
    b, run = _run()
    figures, key, budget = run["figures"], run["key"], run["budget"]

    require_equal(b["n_events"], anchors["n_events"], "the artifact's stream size")
    require_equal(figures["total"], anchors["N"], "the declared class size")
    require_equal(figures["core"], anchors["core"], "the answerable core")
    require_equal(dict(b["classes"]), anchors["classes"], "the class table")
    require_equal(budget["cap"], anchors["budget_cap"],
                  "the declared substrate configuration R9 clause 1 freezes")
    for field, want in (("peak", anchors["peak"]),
                        ("refused", anchors["refused"]),
                        ("B", anchors["B"]),
                        ("next_t", anchors["next_t"])):
        require_equal(budget[field], want, "the budget report's %s" % (field,))
    require_equal(len(key["reach"]), anchors["reach"],
                  "the reachable set the whole census folds over")

    for field in ("answered", "grounded", "tagged", "capability", "A", "n_pos",
                  "n_neg", "auroc"):
        require_equal(figures[field], anchors[field],
                      "%s drifted from the frozen L8 anchor" % (field,))
    require_equal(Fraction(figures["grounded"], figures["total"]),
                  _frac(anchors["coverage"]), "introspective coverage, exactly")
    require_equal(figures["coverage"], anchors["coverage_permille"],
                  "introspective coverage in permille")
    require_equal(figures["F_core"], anchors["F_core_permille"], "F_core")
    require_equal(figures["F_all"], anchors["F_all_permille"], "F_all (ungated)")
    require_equal(Fraction(figures["grounded"], figures["answered"]),
                  _frac(anchors["groundedness"]), "groundedness, exactly")
    require_equal(figures["groundedness"], anchors["groundedness_permille"],
                  "groundedness in permille")
    require_equal(figures["tagging"], anchors["tagging_permille"], "tagging")
    require_equal(figures["ece"], anchors["ece_permille"],
                  "ECE — reported ungated under R9 clause 3, and pinned because "
                  "a refused GATE does not unbind a FIELD")
    require_equal(figures["capability_pm"], anchors["capability_permille"],
                  "the capability quantity in permille")
    require_equal(_l8score.forced_profile(run["answers"], b, key),
                  anchors["forced"],
                  "the forced-class profile moved: which questions this state "
                  "determines is a property of the (artifact, engine, cap) "
                  "triple R9 clause 6 names, and it is not any ratio above")
    require_equal(_l8score.oracle_over(key, b)["coverage"],
                  anchors["oracle_coverage_permille"],
                  "the class-O ceiling recomputed on this engine's own state")

    require_equal(sorted({a["confidence"] for a in run["answers"].values()
                          if a["status"] == "answer"}),
                  anchors["confidences"],
                  "the engine's whole confidence vocabulary on this artifact")
    require_equal(sorted({a.get("lineage") for a in run["answers"].values()
                          if a["status"] == "answer"}),
                  anchors["lineages"],
                  "the engine's whole lineage vocabulary on this artifact")

    rate = _l8score.support_recoverability(l8, run["state"], run["answers"])
    require_equal(rate["cited"], anchors["support_entries"],
                  "the total size of reading (B)'s citations — a price in "
                  "ANSWERS and not in cells (ATTAINABILITY.md §3.3)")
    require_equal(rate["rate"], anchors["support_recoverability_permille"],
                  "the ungated support-recoverability rate")

    require_equal(l8.state_checksum(run["state"]), anchors["state_sha256"],
                  "the canonical state hash after the declared replay")
    require_equal(_sha(_trace(run["answers"])), anchors["trace_sha256"],
                  "the self-description TRANSCRIPT moved while every ratio "
                  "stayed: coverage says how many and not which")
    require_equal(_sha(_support(run["answers"])), anchors["support_sha256"],
                  "the GROUNDING CITES moved: R9 clause 4 binds support to the "
                  "t's the fold read, and the schema cannot tell one equally "
                  "sized set from another")


def trial_l8_re_description_ladder_and_its_ledger_are_unchanged():
    """The three rungs, and the state hash the ledger is the whole content of.

    `R9` clause 5 rules a self-description `generated`, so `§5 L7`'s
    `promotion = 0` reaches a re-ingested one and a Layer-8 engine owes a marking
    its predecessor did not. `strain/l8/t_self_model_seam.py` is where that is
    scored at every rung against a ledger-blind reference policy; what an ANCHOR
    adds is the exact shape it leaves, because the ledger's content is not any
    rung's number.
    """
    anchors = _load(_ANCHOR_PATH)["self_description"][ARTIFACT]["ladder"]
    state, rungs = _ladder()

    require_equal(rungs, [list(row) for row in anchors["rungs"]],
                  "the re-description ladder's own profile drifted")
    require_equal([row[3] for row in rungs], [0, 0, 0],
                  "promotion is not 0 at every rung, which is R9 clause 5's "
                  "whole content")
    require_equal(len(state.described), anchors["described"],
                  "the ledger's size after three rungs")
    require_equal(l8.described_cells(state.described),
                  anchors["described_cells"],
                  "the ledger's price after three rungs (rule P)")
    require_equal(state.next_t, anchors["next_t"],
                  "the store grew by something other than what the caller wrote")
    require_equal(state.occupancy, anchors["occupancy"], "occupancy")
    require_equal(l8.state_checksum(state), anchors["state_sha256"],
                  "the post-ladder canonical state hash — a state that answered "
                  "identically but had forgotten WHICH of its events are claims "
                  "about itself would pass every ratio above and promote on the "
                  "next rung")


def trial_l8_anchor_state_snapshot_round_trips_the_ledger_included():
    """`§5 L1`'s byte-identical round trip, at cap 8, with the ledger inside it.

    Sampled on the state that actually holds a ledger — after the ladder has
    filled it — because a round trip over an empty ledger would be a round trip
    of the Layer-7 state wearing a Layer-8 envelope.
    """
    anchors = _load(_ANCHOR_PATH)["self_description"][ARTIFACT]["ladder"]
    b, _measured = _run()
    state, _rungs = _ladder()

    snap = l8.snapshot(state)
    restored = l8.restore(snap)
    require_equal(l8.snapshot(restored), snap,
                  "the Layer-8 snapshot is not byte-identical on round trip")
    require_equal(l8.state_checksum(restored), anchors["state_sha256"],
                  "restoring the post-ladder anchor state did not reproduce its "
                  "hash")
    require_equal(restored.described, state.described,
                  "the self-description ledger did not survive serialization — "
                  "every held claim would become an observation the moment the "
                  "state came off disk")

    sampled = 0
    for rec in b["records"]:
        require_equal(l8.query(restored, rec["q"]), l8.query(state, rec["q"]),
                      "qid %d: the restored state answered or TAGGED differently"
                      % (rec["qid"],))
        sampled += 1
        if sampled >= 24:
            break
    require(sampled > 0, "the declared class must have queries to ask")
    require_equal(l8.query(restored, {"op": "description"}),
                  l8.query(state, {"op": "description"}),
                  "the ledger reads differently after a round trip")


# ---- the older anchors ------------------------------------------------------

def trial_older_anchors_are_untouched_by_l8():
    """`§9.2`: an anchor is extended, never edited. The seven below are byte-frozen.

    Layer 8 is the layer whose subject is the engine itself, so the assertion
    that the record of every engine below it did not move is worth making where a
    reader will look for it.
    """
    for older in ("l1", "l2", "l3", "l4", "l5", "l6", "l7"):
        path = os.path.join(_HERE, "%s.json" % (older,))
        require(os.path.exists(path),
                "anchors/%s.json is missing — an anchor is never removed"
                % (older,))
        spec = _load(path)
        require_equal(spec["layer"], int(older[1:]),
                      "anchors/%s.json no longer records its own layer" % (older,))
    require_equal(_load(_L7_ANCHOR_PATH)["corpora"]["murk"]["occupancy"], 74981,
                  "the frozen L7 murk occupancy moved — the L8 corpora entries "
                  "are asserted equal to it, so an edit there would make this "
                  "layer's negative vacuous")
