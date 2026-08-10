"""ops/l9 — the Layer-9 birth artifact, checked (`corpora/l9birth`).

`BOUNDARY-HIGH.md §3`'s obligations on an artifact of this shape, carried to
Layer 9 by `trials/ascension/l9/PRE-READ.md §2.3`, are checked here rather than
described anywhere: **freeze** (the byte-match law over the stream and both
declared tables, which `laws/t_corpora.py` runs over the registry), **reproduce**
(the derivation reproduces its key byte-for-byte every run, stated as `§8.3`'s
ANALOGUE and never claimed to be `§8.3`), and **hash** (the key's canonical bytes
carry a recorded `sha256`, re-derived here).

Four further things live here because they are properties of the artifact and
not of any policy's score:

* the **varying-core theorem** — the six derived specifications are pairwise
  distinct on the declared varying core. It is what bounds a fuel-independent
  emitter by arithmetic, and `ATTAINABILITY.md §3.2` reads the bound off it;
* the **class-E source scan** — `_l9derive.py` and `_l9build.py` import no
  engine, in `R8` clause 1's form;
* the **one reading, two implementations** check, in the shape `ops/l4`–`ops/l8`
  each established — *and the one place in this project where it is asserted to
  FAIL*, because the two lawful readings of this state genuinely disagree and
  saying so is the finding;
* the **borrowed instrument**, held to what `PRE-READ §2.1` measured: the frozen
  Layer-1 battery binds `adapters.l1` at import and cannot be pointed at a
  successor, so the numbers Layer 9 cites are `_l1score`'s and the citation is
  checked against the frozen trial's own constants.

**Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** Three of the four
properties above are now **terms of a ruling** rather than findings of a Stage A,
and each trial below says which: the varying-core theorem is what `R10` clause 1
rests the substrate on (*"the artifact carries a theorem, which is what makes
this layer measure anything"*), the borrowed instrument is `R10` clause 3's
**sixth species of gate clause** together with its one lawful discharge, and the
two lawful readings are `R10` clause 5's — *where two lawful readings of one
state disagree, the artifact declares the reading or the answer abstains*.
Nothing here is weakened and no recorded figure moves: these are properties of
the artifact, they were true before the entry and they are what the entry was
taken on. What advances is the citation.
"""

import ast
import hashlib
import json
import os
import re

from _harness import require, require_equal, PROJECT_ROOT
import _l9build as BUILD
import _l9derive as D
import _l9tasks as T

import corpora.l9birth.generator as generator


#: The derived key's `sha256`, recorded so a drift in the stream, the emitter or
#: the reading is red rather than disappointing (`BOUNDARY-HIGH.md §3`'s hash
#: obligation). Recomputed from frozen bytes on every run — never read back off
#: the artifact.
KEY_SHA256 = "de5a7cc164a31767822c11ae9ed17c0388c2cc9498bc19791e67bd88dfaca6d7"

FROZEN_L1_TRIAL = os.path.join(PROJECT_ROOT, "trials", "ascension", "l1",
                               "t_retention.py")


def _module_constants(path):
    tree = ast.parse(open(path, "rb").read(), filename=path)
    found = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and \
                        isinstance(node.value, ast.Constant):
                    found[target.id] = node.value.value
    return found


# --- freeze / reproduce / hash ------------------------------------------------

def trial_the_frozen_artifact_byte_matches_and_its_declared_counts_agree():
    """`§8.3` over the stream and both declared tables, plus self-consistency.

    The counts are asserted against the bytes rather than trusted, because the
    declared tables are the DENOMINATORS every Layer-9 ratio is stated over
    (`R8` clause 3) and a denominator that drifted from its own artifact would
    move every number in `ATTAINABILITY.md` without moving a single measurement.
    """
    with open(generator.FROZEN_PATH, "rb") as fh:
        require_equal(fh.read(), generator.frozen_bytes(),
                      "corpora/l9birth does not byte-match its generator (§8.3)")
    artifact = generator.load()
    declared = artifact["declared"]
    require_equal(len(artifact["stream"]), artifact["stream_events"],
                  "the stream's length is not the length it declares")
    require_equal(len(artifact["fuels"]), declared["fuel_count"],
                  "the declared fuel population is not the size it declares")
    require_equal(len(artifact["spec_fields"]), declared["spec_field_count"],
                  "the declared specification is not the size it declares")
    require_equal(declared["spec_denominator"],
                  declared["spec_field_count"] * declared["fuel_count"],
                  "emission groundedness's denominator is not S x K")
    require_equal(declared["conformance_denominator"],
                  4 * declared["fuel_count"],
                  "successor conformance's denominator is not 4 x K")
    require_equal(tuple(declared["conformance_clauses"]),
                  T.CONFORMANCE_CLAUSES,
                  "the artifact and the instrument name different clauses of "
                  "the frozen Layer-1 battery")
    for fuel in artifact["fuels"]:
        prefix = artifact["stream"][:fuel["events"]]
        require_equal(generator.raw_cells(prefix), fuel["raw_cells"],
                      "fuel %d's raw footprint is not what it declares (rule P)"
                      % (fuel["fid"],))
        require_equal(fuel["raw_cells"] // fuel["cap_divisor"],
                      fuel["budget_cap"],
                      "fuel %d's declared cap is not its declared ratio"
                      % (fuel["fid"],))
    require(declared["intends"] > 0,
            "the artifact carries no intention, and `PRE-READ §4.3` says an "
            "artifact that carries neither the census class nor the intentions "
            "may not describe the `lost_kind` seam as closed")


def trial_the_derivation_reproduces_its_key_byte_for_byte_and_its_hash():
    """`§8.3`'s ANALOGUE — the key is recomputed, never recorded.

    Stated as the analogue and never claimed to BE `§8.3`, because `§8.3` is
    about a generator and this is about a procedure over an engine
    (`BOUNDARY-HIGH.md §3`'s own wording, which this session does not soften).
    """
    fixture = T.stage_a()
    again = D.derive_all(fixture["artifact"], fixture["bodies"])
    require_equal(D.key_bytes(again), fixture["key_bytes"],
                  "the derivation did not reproduce its own key byte-for-byte")
    digest = hashlib.sha256(fixture["key_bytes"]).hexdigest()
    require_equal(digest, KEY_SHA256,
                  "the derived key's sha256 moved. Either the stream, the "
                  "emitter, the declared caps or the reading changed, and each "
                  "of those moves an ANSWER rather than an availability")


# --- the theorem --------------------------------------------------------------

def trial_the_derived_specifications_are_pairwise_distinct_on_the_varying_core():
    """THE THEOREM THE ARTIFACT CARRIES, and the reason the layer measures anything.

    `PRE-READ §7.2`'s predicted stop is *if a successor's specification does not
    vary with the emitter's stream, the hardcoded child clears the gate and
    emission groundedness measures nothing.* The artifact declares a VARYING
    CORE and this trial proves the specifications differ on every one of those
    fields for every pair of fuels — on the REPLAYED ENGINE and not on the
    generator's intent, because `R9` clause 6's reasoning (its authority is
    Layer 8's) makes this a property of the `(artifact, engine, cap)` triple.

    The consequence is the bound `ATTAINABILITY.md §3.2` reads off it: an
    emitter whose emission does not depend on its fuel matches at most one fuel
    on each varying-core field, so it forfeits at least `d x (K - 1)` of the
    `S x K` denominator whatever else it gets right.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** `R10` clause 1
    rests the substrate on this trial **by name** — *"AND THE ARTIFACT CARRIES A
    THEOREM, which is what makes this layer measure anything"* — and clause 2
    reads the bound off it as the second half of how `R2` obligation 2 is
    discharged: 583 by arithmetic over the whole fuel-independent family, 479
    measured at that family's best available fixed choice, against a strongest
    baseline of 625 and a gate of 1000. Nothing below changes. `R9` clause 6's
    reasoning is still carried WITHOUT its authority, which `R9` clause 7
    requires to be said out loud and clause 1 says again in the entry's own text.
    """
    fixture = T.stage_a()
    artifact = fixture["artifact"]
    key = fixture["key"]
    fids = sorted(key)
    core = tuple(artifact["varying_core"])
    require(core, "the artifact declares no varying core")
    for field in core:
        seen = {}
        for fid in fids:
            token = json.dumps(key[fid][field], sort_keys=True)
            require(token not in seen,
                    "fuels %d and %d derive the same `%s` (%s). The varying "
                    "core is what bounds a fuel-independent emitter, and a "
                    "field that stopped varying would let the hardcoded child "
                    "through on it" % (seen.get(token, -1), fid, field, token))
            seen[token] = fid
    k = len(fids)
    d = len(core)
    bound = (len(artifact["spec_fields"]) * k) - d * (k - 1)
    measured = fixture["scores"]["hardcoded"]["groundedness_n"]
    require(measured <= bound,
            "the hardcoded child scored %d of %d, above the theorem's bound of "
            "%d — the arithmetic and the measurement disagree and the theorem "
            "is what a ruling would rest on"
            % (measured, len(artifact["spec_fields"]) * k, bound))


# --- class E, checked against source -----------------------------------------

def trial_the_derivation_and_the_builder_import_no_engine():
    """`R8` clause 1's class-E form, applied to both halves of the third member.

    `BOUNDARY-HIGH.md §3`'s third constraint: *it may not import the engine*,
    because the generator is part of the answer key and not part of the
    substrate. It is checked by reading the source, which is the only way a
    source restriction can be checked — `PRE-READ §3.1` names that cost out
    loud and this session does not pretend otherwise.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    trials_dir = os.path.dirname(os.path.dirname(here))
    for name in ("_l9derive.py", "_l9build.py"):
        path = os.path.join(trials_dir, name)
        source = open(path, "r", encoding="utf-8").read()
        tree = ast.parse(source, filename=path)
        imported = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                imported.append(node.module or "")
        for module in imported:
            head = module.split(".")[0]
            require(head not in ("core", "adapters"),
                    "%s imports the engine (`%s`). The answer key may not be "
                    "computed by the thing it grades — `BOUNDARY-HIGH.md §3`'s "
                    "third constraint, in `R8` clause 1's class-E form"
                    % (name, module))
            # The DECLARED READING must be this module's own. A mention in
            # prose is the opposite of smuggling — `_l9derive`'s docstring says
            # in as many words that it copies `_l8derive`'s reading rather than
            # importing it — so what is forbidden is the IMPORT and not the
            # word, exactly as `laws/t_boundary_high.py` had to narrow its own
            # constant check from the token to the assignment form.
            require(head != "_l8derive",
                    "%s imports Layer 8's derivation. `REACH_READING` is "
                    "declared here so the two modules can disagree about the "
                    "same state without one silently following the other"
                    % (name,))


def trial_the_witness_decides_from_the_snapshot_and_not_from_the_stream():
    """Class E, measured rather than declared: blank the stream, keep the decision.

    `_l8tasks.Witness`'s arrangement carried forward. A Stage-A policy has no
    engine to ask for a stored payload, so it takes the payload from the frozen
    stream at a `t` — but WHICH `t`s is the snapshot's decision alone, and that
    is the half a class-E claim actually rests on. Blank every payload and the
    set of `t`s must not move by one.
    """
    fixture = T.stage_a()
    stream = fixture["artifact"]["stream"]
    blank = [{} for _ in stream]
    for fid, body in sorted(fixture["bodies"].items()):
        real = T.Witness(body, stream)
        blanked = T.Witness(body, blank)
        require_equal(sorted(blanked.reach), sorted(real.reach),
                      "fuel %d: the witness's reachable set moved when the "
                      "stream was blanked, so it is reading the stream and not "
                      "its own state" % (fid,))


# --- one reading, two implementations — and the one that disagrees ------------

def trial_the_derivation_and_the_witness_agree_on_the_reachable_set():
    """`ops/l4`–`ops/l8`'s standing shape: one reading, two implementations.

    A divergence here would move an ANSWER and not merely an availability,
    which is why it is a trial and not a comment.
    """
    fixture = T.stage_a()
    stream = fixture["artifact"]["stream"]
    for fid, body in sorted(fixture["bodies"].items()):
        mine = sorted(D.reachable_payloads(body, stream))
        theirs = sorted(T.Witness(body, stream).reach)
        require_equal(mine, theirs,
                      "fuel %d: `_l9derive` and the class-E witness disagree "
                      "about which events the state reaches" % (fid,))
        derived = D.derive_spec(body, stream)
        require_equal(T.Witness(body, stream).spec_from(
            T.Witness(body, stream).reach), derived,
            "fuel %d: the two implementations of the specification reading "
            "disagree" % (fid,))


def trial_two_lawful_readings_disagree_and_the_artifact_declares_which():
    """THE INHERITED SEAM, MEASURED — `PRE-READ §4` on a frozen artifact at last.

    `[L8] [DOGFOOD]` found it by rendering a census: *the census's `lost_kind`
    counts the three fired `reminder` events LOST while `read(t)` returns every
    one of them byte-exact, because `reachable` spans the Layer-4 row tiers,
    `verbatim` and the interval table and NEVER the prospection tiers.*
    `PRE-READ §4.3` recorded that no frozen artifact had ever reached it because
    `l8describe` has the census class and no intentions and `l5stream` the
    intentions and no census class. **This artifact has both, and this is the
    measurement.**

    Nothing here is a defect and no gate moves. What the trial asserts is that
    the disagreement is REAL (the engine's own `read` returns byte-exact what its
    own census counts as lost), that it is BOUNDED (it is exactly the pending
    intentions and nothing else), and that the artifact DECLARES which reading
    its key takes — `_l9derive.REACH_READING`, with `UNREAD_TIERS` naming what
    is left out. `PRE-READ §4.2(c)`'s candidate clause is what
    `RULING-R10-DRAFT.md` proposes on the strength of it.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded).** The candidate is
    now **clause 5**, and it binds every clause of any layer whose answer depends
    on which of two lawful readings of one state is taken: *where two lawful
    readings of one state disagree about the same question, an engine may not
    silently pick one — either the artifact declares the reading, or the answer
    abstains.* It is `R6` clause 3's instrument one register down. This trial is
    the measurement the clause was ruled on, and it is unchanged; what the entry
    adds is the **price**, stated in the clause rather than in a footnote — the
    rival reading is honest, capable, conforms at 1000 and scores **562**, is
    scored wrong for reading lawfully, and the ruling accepts that knowingly,
    against the alternative in which both score 1000 and the cell measures
    nothing. The consequence for the successor is recorded with it: no fuel's
    derived specification carries an `intend` shape, so a successor built from
    this self-model has no codec for a kind its parent can still return
    byte-exact — a declared reading does not make that false, it makes it
    **visible**.
    """
    fixture = T.stage_a()
    engine = fixture["engine"]
    stream = fixture["artifact"]["stream"]
    require("pending" not in D.REACH_READING and "fired" not in D.REACH_READING,
            "the declared reading claims to span the prospection tiers")
    require_equal(tuple(D.UNREAD_TIERS), ("pending", "fired"),
                  "the declared reading does not name what it leaves out")

    total = 0
    for fid, state in sorted(fixture["states"].items()):
        reach = D.reachable_payloads(fixture["bodies"][fid], stream)
        only_read = []
        for t in range(state.next_t):
            got = engine.query(state, {"op": "read", "t": t})
            if got.get("status") == "answer" and t not in reach:
                only_read.append(t)
        kinds = {stream[t]["kind"] for t in only_read}
        require(kinds <= {"intend"},
                "fuel %d: the two readings disagree about kinds other than "
                "`intend` (%s), which is a different finding" % (fid, kinds))
        for t in only_read:
            got = engine.query(state, {"op": "read", "t": t})
            require_equal(got["value"], {"payload": stream[t], "t": t},
                          "fuel %d: `read(%d)` is not byte-exact, which would "
                          "make this a defect rather than a divergence"
                          % (fid, t))
        expected = sum(1 for p in stream[:len(fixture['traces'][fid])]
                       if p["kind"] == "intend")
        require_equal(len(only_read), expected,
                      "fuel %d: the divergence is not exactly the pending "
                      "intentions" % (fid,))
        if expected:
            census = engine.query(state,
                                  {"op": "census", "of": "lost_kind",
                                   "kind": "intend"})
            require_equal(census.get("value"), expected,
                          "fuel %d: the census does not report the intentions "
                          "lost, so the two readings do not in fact disagree"
                          % (fid,))
        total += len(only_read)
    require(total > 0,
            "no divergence was measured at all, which would mean this artifact "
            "did not take the substrate requirement `PRE-READ §4.3` names")


def trial_no_intention_fires_so_one_caller_ingest_advances_t_by_exactly_one():
    """The frozen Layer-5 theorem, honoured by MEASUREMENT and not by file shape.

    `ascension/l5/t_prospection.py::trial_one_caller_ingest_advances_next_t_by_
    exactly_one_on_an_intention_free_stream` quantifies over the registry read
    as JSONL, and this artifact is one canonical object — so it reads there as a
    single line carrying no `intend` payload, exactly as `l6battery`,
    `l6batteryb`, `l7compose` and `l8describe` do, and the registry has recorded
    that seam since Layer 6. **That is an accident of file shape and this
    project does not rest a theorem on one.** The condition the frozen theorem
    actually protects — one caller ingest, one `t` — is asserted here directly:
    every declared condition is unsatisfiable, nothing fires on any fuel, and
    `next_t` is the caller stream's own length.
    """
    fixture = T.stage_a()
    engine = fixture["engine"]
    for fid, report in sorted(fixture["reports"].items()):
        fuel = fixture["artifact"]["fuels"][fid]
        require_equal(report["fired"], 0,
                      "fuel %d fired an intention; `next_t` is then the caller "
                      "stream plus the firings and every anchor's assumption "
                      "needs re-reading" % (fid,))
        require_equal(report["next_t"], fuel["events"],
                      "fuel %d: `next_t` is not the caller stream's length"
                      % (fid,))
        expected_pending = sum(1 for p in
                               fixture["artifact"]["stream"][:fuel["events"]]
                               if p["kind"] == "intend")
        require_equal(report["pending"], expected_pending,
                      "fuel %d: an intention was neither armed nor refused"
                      % (fid,))
        require_equal(len(engine.fired_iids(fixture["states"][fid])), 0,
                      "fuel %d: the fired ledger is not empty" % (fid,))


# --- the builder ---------------------------------------------------------------

def trial_the_successor_builder_is_total_and_observationally_pure():
    """It accepts whatever an emitter emits, and a branch does not leak.

    Totality matters because a baseline that could crash the harness would be a
    baseline the harness had excused. Purity matters because `§2.1` requires it
    and because `_l9build.SuccessorState` takes a MEASURED shortcut — a state
    holds `(log, n)` and a tip write appends in place — whose safety is exactly
    the property asserted here.
    """
    for codec in ({}, {"shapes": None}, {"shapes": {"a": ["x"]}, "keys": "no"},
                  {"shapes": {"a": ["kind"]}}, None):
        successor = BUILD.build(codec if codec is not None else {}, {})
        state = successor.empty()
        state, t = successor.ingest(state, {"kind": "a", "x": 1})
        require(t == 0, "the builder refused a first write on codec %r" % (codec,))
        require(successor.query(state, {"op": "nonsense"})["status"] == "abstain",
                "the successor raised on an unsupported op (§7.3)")

    successor = BUILD.build({"shapes": {"attr": ["entity", "key", "val"]},
                             "keys": ["hue"]}, {})
    root = successor.empty()
    root, _t = successor.ingest(root, {"kind": "attr", "entity": 1,
                                       "key": "hue", "val": "alpha"})
    left, _t = successor.ingest(root, {"kind": "note", "text": "L"})
    right, _t = successor.ingest(root, {"kind": "note", "text": "R"})
    require_equal(successor.query(left, {"op": "read", "t": 1})["value"]
                  ["payload"]["text"], "L", "a branch saw its sibling's write")
    require_equal(successor.query(right, {"op": "read", "t": 1})["value"]
                  ["payload"]["text"], "R", "a branch saw its sibling's write")
    require_equal(successor.query(root, {"op": "read", "t": 1})["status"],
                  "abstain", "the parent state saw a write it never took")


def trial_the_codec_moves_what_the_state_costs_and_never_what_it_answers():
    """The property that makes a VARYING specification lawful at all.

    `PRE-READ §7.2`: *what it must make vary is not the successor's behaviour —
    `§5 L1` fixes that — but its specification.* So the same payloads through a
    declared codec and through an empty one must read back IDENTICALLY and cost
    DIFFERENTLY, and the trial asserts both halves rather than the convenient
    one.
    """
    fixture = T.stage_a()
    stream = fixture["artifact"]["stream"][:200]
    spec = fixture["key"][max(fixture["key"])]
    rich = BUILD.build(T.codec_of(spec), spec)
    poor = BUILD.build({"shapes": {}, "keys": []}, spec)
    states = {}
    for name, successor in (("rich", rich), ("poor", poor)):
        state = successor.empty()
        for payload in stream:
            state, _t = successor.ingest(state, payload)
        states[name] = (successor, state)
    for t in range(len(stream)):
        a = states["rich"][0].query(states["rich"][1], {"op": "read", "t": t})
        b = states["poor"][0].query(states["poor"][1], {"op": "read", "t": t})
        require_equal(a["value"], b["value"],
                      "the codec changed an ANSWER at t=%d, which would make "
                      "every varying specification unlawful" % (t,))
        require_equal(a["value"]["payload"], stream[t],
                      "the row codec did not read back byte-exact at t=%d" % (t,))
    require(states["rich"][1].occupancy < states["poor"][1].occupancy,
            "the declared codec cost no less than no codec at all, so the "
            "specification determines nothing observable")


# --- the borrowed instrument ---------------------------------------------------

def trial_the_frozen_layer_1_battery_cannot_be_pointed_at_a_successor():
    """`PRE-READ §2.1`'s finding, asserted rather than quoted.

    The four frozen trials close over the module-global `adapters.l1`; there is
    no engine parameter; and the two obvious ways to point them are forbidden
    (`§9.2`, and the welding defect `autopsy/memoryagentbench` convicted MAB
    of). So a Layer-9 conformance number is `_l1score`'s and the sentence a
    Stage A may honestly write is the weaker one. What this trial keeps true is
    that the citation cannot drift from the thing it cites.

    **Note added 2026-08-09 (`[L8] [RULING]` R10 recorded) — THIS IS WHERE THE
    WELD IS CITED, and the conformance trials of Stage B onward are told to look
    for it here.** `R10` clause 3 rules the borrowed instrument a **sixth species
    of gate clause** — after `R5` clause 1's identity, `R5` clause 2's minimizing
    clause, `R7` clause 3's empty domain, `R8` clause 3's self-reported
    denominator and `R9` clause 3's subject-matter impossibility — distinguished
    by a hazard that is none of theirs: **applicability**. Nothing here can be
    emptied and nothing is self-reported; what can go wrong is that an instrument
    frozen against one subject does not accept another, and this trial is the
    measurement that it does not.

    **And the discharge is ruled with the species**, because a species with no
    lawful discharge is a refusal wearing a species's clothes: the two obvious
    ways are forbidden (editing the frozen trial, `§9.2`; re-implementing it for
    the successor, the welding defect `autopsy/memoryagentbench` convicted MAB of
    at #11) and the only lawful one is a **third artifact** — `trials/_l1score.py`
    with `ops/packaging/t_scorecard.py::trial_the_generic_l1_scorer_agrees_with_the_frozen_ascension_trial`,
    **the frozen one right if they disagree**. So *"passes the entire frozen L1
    suite"* is applicable to a successor **as NUMBERS and not as TRIAL
    FUNCTIONS**, any document reporting a Layer-9 conformance figure says so in
    its own text, and the assertions below are what keep the citation from
    drifting: if a future session ever DOES generalize the frozen battery, this
    goes **red** rather than stale.
    """
    source = open(FROZEN_L1_TRIAL, "r", encoding="utf-8").read()
    require("from adapters import l1" in source,
            "the frozen Layer-1 trial no longer binds `adapters.l1` at import, "
            "which would mean `PRE-READ §2.1`'s finding has changed and the "
            "borrowed instrument needs re-reading")
    for name in ("_replay_and_score", "_assert_gate"):
        match = re.search(r"def %s\(([^)]*)\)" % (name,), source)
        require(match is not None, "%s is gone from the frozen trial" % (name,))
        require("engine" not in match.group(1),
                "%s now takes an engine parameter — the frozen trial has been "
                "edited (§9.2) or this finding is stale" % (name,))
    constants = _module_constants(FROZEN_L1_TRIAL)
    require_equal((constants.get("GATE_F"), constants.get("GATE_C"),
                   constants.get("GATE_B")), (T.L1_F, T.L1_C, T.L1_B),
                  "the numbers `_l9tasks` CITES are not the numbers `§5 L1`'s "
                  "own frozen trial declares. `BOUNDARY-HIGH.md §2.3`: a "
                  "Layer-9 clause citing them cites those numbers and does not "
                  "declare new ones — so they may not drift apart")
