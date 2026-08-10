"""ops/l9 — the Layer-9 ENGINE's own pieces: the reading, the vocabulary, the class.

`ops/l9/t_l9birth.py` is Stage A's — the frozen artifact, the derivation, the
theorem on the replayed Layer-8 engine, the weld. `ops/l9/t_stage_b.py` is Stage
B's — the instrument, the declared vocabulary, the constants' home. This file is
**Stage C's and Stage D's**: the correctness of the pieces `core/layers/l9_birth.py`
adds, checked where a battery would not look.

Six trials, and each is a discipline this project already keeps:

| trial | the discipline |
|---|---|
| the declared reading, two implementations, over the whole registry | `ops/l4`–`ops/l8`'s standing shape, plus the **spec-free theorem** `ops/l8`'s census-free theorem is one layer down |
| the engine's declared vocabulary agrees with the artifact's | one reading, two implementations — and NOT a licence for either to consult the other |
| `§3.5` through the frozen instrument | the citation may not drift from what it cites (`R10` clause 3's shape, applied to a function) |
| the untagged diagnostic class at cap 9, pinned both ways | `README-l7 §5`'s class, extended deliberately or not at all |
| the engine reads NOTHING but its own state | `R10` clause 6(b)'s *"alone"*, which at an engine is **structural** and not a promise |
| the inheritance battery binds only the engine under test | the Stage-B defect Stage C found, made un-widenable |
"""

import ast
import json
import os
from fractions import Fraction

from _harness import require, require_equal

import _l9derive as D
import _l9score
from adapters import l9

_HERE = os.path.dirname(os.path.abspath(__file__))
_TRIALS = os.path.dirname(os.path.dirname(_HERE))
_ROOT = os.path.dirname(_TRIALS)

ENGINE_SOURCE = os.path.join(_ROOT, "core", "layers", "l9_birth.py")
INHERITANCE = os.path.join(_TRIALS, "inheritance", "l9", "t_inheritance.py")

#: `README-l7 §5`'s inherited untagged diagnostics, and Layer 9's own ledger
#: joining them. The class is pinned in BOTH directions: an ordinary verb losing
#: its tag, or one of these quietly gaining one, is a DIFFERENT finding.
UNTAGGED_OPS = ("birth", "calibration", "consolidation", "count", "lineage",
                "profile", "prospection")

#: The two Layer-8 ops that ARE tagged, asserted unchanged at cap 9 — `R10`
#: ratifies no change to them and an engine that moved one would be reworking
#: provenance machinery `inheritance/l9`'s Layer-8 row gates as an identity.
TAGGED_OPS = ("census", "description")

#: Near-misses whose refusal is `BIRTH_FORM`'s edge rather than its centre.
NEAR_MISSES = (
    {"kind": "spec"},                                    # no field at all
    {"kind": "spec", "reach": True},                     # bool is not an integer
    {"kind": "spec", "reach": 1, "nope": 2},             # an undeclared field
    {"kind": "spec", "keys": {}},                        # array field, object value
    {"kind": "spec", "shapes": []},                      # object field, array value
    {"kind": "spec", "header": "20"},                    # integer field, string
    {"kind": "census", "of": "reach", "value": 1},       # Layer 8's claim, not this
    {"kind": "note", "reach": 1},                        # right fields, wrong kind
    "spec",                                              # not an object
)

WELL_FORMED = (
    {"kind": "spec", "reach": 245},
    {"kind": "spec", "entities": 40, "header": 15, "reach": 245},
    {"kind": "spec", "keys": ["hue"], "kinds": ["attr"], "weights": [1],
     "shapes": {"attr": ["entity", "key", "val"]}, "entities": 40,
     "header": 15, "reach": 245, "mean_cost_pm": 4984},
)


def _payloads_of(gen):
    """Every caller payload a frozen corpus carries — `ops/l8`'s walker, reused.

    The artifact members are single canonical JSON objects rather than event
    streams, so their payloads live under `stream` where they have one. Reading
    them as one opaque line would make the theorem below vacuous on exactly the
    artifacts most likely to carry a specification-shaped payload.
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


# ---- 1. the declared reading, and the spec-free theorem ---------------------

def trial_the_declared_reading_has_two_implementations_and_no_corpus_carries_one():
    """`BIRTH_FORM` read twice, and the theorem every Layer-9 anchor rests on.

    **One reading, two implementations**, in the shape `ops/l4`–`ops/l8` each
    established. What a divergence would move is not availability but LINEAGE: a
    payload the engine failed to read as a claim about a successor is one it
    would later report as observed fact, which is `R10` clause 4's whole subject.

    **And the spec-free theorem**, which is `ops/l8`'s census-free theorem one
    layer down and carries the same weight: **no frozen corpus carries a
    specification-shaped payload**, so the `born` ledger is empty on every replay
    but a fixture's and a caller's, it costs **0 cells** on the binding artifact,
    and every Layer-9 anchor and every inherited battery at cap 9 may assume it.
    A corpus frozen later that DID carry one goes red here — and forces whoever
    froze it to say what it means for the anchors — rather than surfacing as a
    drifted hash with no explanation attached.
    """
    from corpora import registry

    def independent(payload):
        if not isinstance(payload, dict):
            return False
        if payload.get("kind") != l9.SPEC_KIND:
            return False
        rest = [k for k in payload if k != "kind"]
        if not rest:
            return False
        for name in rest:
            tag = l9.SPEC_FIELD_TYPES.get(name)
            if tag is None:
                return False
            value = payload[name]
            if tag == "integer":
                if not isinstance(value, int) or isinstance(value, bool):
                    return False
            elif tag == "array":
                if not isinstance(value, list):
                    return False
            elif not isinstance(value, dict):
                return False
        return True

    for payload in WELL_FORMED:
        require(l9.emits_successor(payload),
                "the declared reading refuses a well-formed claim: %r" % (payload,))
        require(independent(payload),
                "this trial's own copy refuses %r" % (payload,))
    for payload in NEAR_MISSES:
        require(not l9.emits_successor(payload),
                "the declared reading admits %r, which is not a claim about a "
                "successor under BIRTH_FORM" % (payload,))
        require(not independent(payload),
                "this trial's copy admits %r" % (payload,))

    carriers = []
    checked = 0
    names = []
    for gen in registry.GENERATED:
        name = os.path.basename(gen.FROZEN_PATH).split(".")[0]
        total = claims = 0
        for payload in _payloads_of(gen):
            total += 1
            checked += 1
            mine, theirs = l9.emits_successor(payload), independent(payload)
            require_equal(mine, theirs,
                          "the two implementations of BIRTH_FORM disagree on a "
                          "frozen payload: %r" % (payload,))
            if mine:
                claims += 1
        require(total > 0,
                "%s yielded no payload, which would make this theorem vacuously "
                "true" % (name,))
        names.append(name)
        if claims:
            carriers.append((name, claims))

    require(checked > 40000,
            "the reading was compared on only %d payloads, which is not the "
            "frozen stock" % (checked,))
    require_equal(carriers, [],
                  "a frozen corpus now carries a successor-specification "
                  "payload. Every Layer-9 anchor and every inherited battery at "
                  "cap 9 assumes the born ledger is empty on the stream it "
                  "replays, and R10 clause 4 makes such a payload something this "
                  "engine MARKS — so the two facts must be reconciled "
                  "deliberately and not discovered as a hash that moved")
    for name in ("sessions", "murk", "l5stream", "l7compose", "l8describe",
                 "l9birth"):
        require(name in names,
                "%s is replayed by a Layer-9 anchor or battery but is no longer "
                "in the registry this theorem quantifies over" % (name,))


# ---- 2. the engine's vocabulary and the artifact's -------------------------

def trial_the_engines_declared_vocabulary_is_the_artifacts_declared_class():
    """Two declarations of one specification, asserted to agree — and NOT shared.

    `BOUNDARY-HIGH.md §2.3` binds emission groundedness to *"the artifact's
    declared successor specification"*, and `R10` clause 6(b) makes *"alone"* a
    property of the emitter's committed source. Those two pull in opposite
    directions unless the engine declares its own vocabulary and something checks
    the two agree: an engine that IMPORTED the artifact's table would be reading
    the answer key, and an engine whose vocabulary silently drifted from it would
    be graded on a denominator it does not speak.

    So `SPEC_FIELD_TYPES` is the engine's own and this is where the agreement
    lives. The behavioural/structural split stays the ARTIFACT's — the engine
    declares what it can fold, the artifact declares how each field is exhibited
    — and that division is asserted too, because a field's exhibition is
    `R10` clause 2's two-sided groundedness and not the engine's to decide.
    """
    b = _l9score.battery()
    require_equal(sorted(l9.SPEC_FIELDS), sorted(b["fields"]),
                  "the engine folds %r and the artifact declares %r. R8 clause 3 "
                  "binds the denominator to the ARTIFACT, so a vocabulary that "
                  "drifted from it would be an engine graded on fields it does "
                  "not speak" % (sorted(l9.SPEC_FIELDS), sorted(b["fields"])))
    require_equal(sorted(b["behavioural"]) + sorted(b["structural"]),
                  ["header", "keys", "shapes"] +
                  ["entities", "kinds", "mean_cost_pm", "reach", "weights"],
                  "the artifact's three-and-five split of exhibition moved")
    for field in b["behavioural"] + b["structural"]:
        require(field in l9.SPEC_FIELD_TYPES,
                "the artifact declares %r and the engine has no type for it"
                % (field,))

    # THE IDENTIFIER FORM AND NOT THE MENTION. This check's own first draft
    # matched the bare token in the file's text and went red on the engine's
    # docstring, which names `corpora/l9birth` in the sentence that says the
    # gate binds there — a false positive of the pattern and a true negative of
    # the purpose, in exactly the shape `laws/t_boundary_high.py`'s smuggled-
    # constant check recorded for itself. Corrected to the `ast` identifier
    # form, which still bites on a reference inside a function body, and
    # recorded rather than quietly widened.
    tree = ast.parse(open(ENGINE_SOURCE, "r", encoding="utf-8").read(),
                     filename=ENGINE_SOURCE)
    forbidden = {"corpora", "l9birth", "_l9derive", "_l9tasks", "_l9build",
                 "registry", "spec_fields", "varying_core", "generator"}
    named = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            named.add(node.id)
        elif isinstance(node, ast.Attribute):
            named.add(node.attr)
        elif isinstance(node, ast.Import):
            named.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            named.add((node.module or "").split(".")[0])
    leaked = sorted(named & forbidden)
    require_equal(leaked, [],
                  "core/layers/l9_birth.py names %r as an identifier. R10 "
                  "clause 6(b) makes `alone` a property of the emitter's "
                  "committed source, and an engine that could reach the "
                  "artifact's own table would be reading the answer key rather "
                  "than folding its own state" % (leaked,))


# ---- 3. §3.5 through the frozen instrument ----------------------------------

def trial_the_permille_is_the_frozen_instrument_and_agrees_with_the_derivations():
    """`§3.5` computed once, cited twice, and the citation may not drift.

    The engine renders `mean_cost_pm` through `l6_meta_memory.permille` — *"the
    instrument every score in this project is rendered by"* — and the derivation
    renders it through `_l9derive.permille`'s integer form. Two implementations
    of one `§3.5` procedure sit on the two sides of `R10` clause 2's *derived*
    half, so a disagreement between them would move a gate cell without either
    side being wrong about anything else.

    The ratio here is a MEAN COST and is greater than one, which is wider than
    the [0,1] domain `permille`'s own docstring describes and the same
    arithmetic: round-half-to-even on an exact rational, no float anywhere
    (`§2.2`). Asserted on a declared grid that includes both half-way cases and
    on every value this artifact actually produces.
    """
    grid = [(0, 1), (1, 1), (1, 2), (1, 3), (2, 3), (1, 8), (3, 8),
            (1, 2000), (3, 2000), (5, 2000), (7, 2000),
            (4984, 1000), (9, 2), (245, 49), (1673, 336)]
    for numerator, denominator in grid:
        mine = l9.permille(Fraction(numerator, denominator))
        theirs = D.permille(numerator, denominator)
        require_equal(mine, theirs,
                      "§3.5 disagrees at %d/%d: the frozen instrument says %r "
                      "and the derivation's integer form says %r"
                      % (numerator, denominator, mine, theirs))
        require(isinstance(mine, int) and not isinstance(mine, bool),
                "§3.5 returned a %s at %d/%d; §2.2 prohibits floats"
                % (type(mine).__name__, numerator, denominator))
    require(D.permille(1, 0) is None,
            "the derivation's permille must report an empty denominator as n/a "
            "rather than raising — §3.4's own rule for an undefined quantity")

    b = _l9score.battery()
    run = _l9score.measure(l9, lambda cap: l9.make_engine(9, cap), b,
                           label="ops-permille", with_conformance=False)
    for fid, spec in sorted(run["key"]["spec"].items()):
        emitted = run["answers"][fid]["value"]["spec"]["mean_cost_pm"]
        require_equal(emitted, spec["mean_cost_pm"],
                      "fuel %d: the engine's mean cost is %r and the "
                      "derivation's is %r" % (fid, emitted, spec["mean_cost_pm"]))
        require(isinstance(emitted, int) and not isinstance(emitted, bool),
                "fuel %d: the emitted mean cost is a %s"
                % (fid, type(emitted).__name__))


# ---- 4. the untagged class at cap 9 -----------------------------------------

def trial_the_untagged_diagnostic_class_at_cap_9_is_pinned_in_both_directions():
    """`README-l7 §5`'s class, extended by exactly one and deliberately.

    Layer 8 attached a reading-(B) tag and `generated` lineage to `census` and
    `description` and to nothing else, and `ops/l8` pinned the six inherited
    diagnostics that stayed untagged. Layer 9 adds `emit`, which is TAGGED under
    `R10` clause 6(a), and `birth`, which is **not** — clause 6(a) takes reading
    (B) on an EMISSION and for nothing else, and Layer 7's `lineage` op is the
    precedent for a layer's own ledger diagnostic over a fact about which events
    carry composed content.

    Pinned in BOTH directions, for `ops/l8`'s reason: an ordinary verb losing its
    tag, or one of the untagged quietly gaining one, is a DIFFERENT finding and
    cannot pass as this one. A later session that tags `birth` does so
    deliberately.
    """
    b = _l9score.battery()
    run = _l9score.measure(l9, lambda cap: l9.make_engine(9, cap), b,
                           label="ops-untagged", with_conformance=False)
    state = run["states"][b["fids"][-1]]

    emission = l9.query(state, {"op": l9.EMIT_OP})
    require_equal(emission["provenance"]["kind"], "aggregate",
                  "R10 clause 6(a): reading (B) under §4.2.3's closed vocabulary")
    require_equal(emission["lineage"], l9.GENERATED,
                  "R10 clause 4: an emission's item is `generated`")

    untagged = []
    for q in ({"op": "birth"}, {"op": "calibration"}, {"op": "consolidation"},
              {"op": "count", "kind": "note"}, {"op": "lineage"},
              {"op": "profile", "entity": 1}, {"op": "prospection"}):
        got = l9.query(state, q)
        require_equal(got["status"], "answer",
                      "the %r diagnostic does not answer at cap 9" % (q["op"],))
        if got.get("provenance") is None:
            untagged.append(q["op"])
        require("lineage" not in got,
                "a lineage field leaked onto a %r Answer at cap 9" % (q["op"],))
    require_equal(sorted(untagged), sorted(UNTAGGED_OPS),
                  "the untagged diagnostic class at cap 9 is %r against the "
                  "declared %r" % (sorted(untagged), sorted(UNTAGGED_OPS)))

    for op in TAGGED_OPS:
        q = {"op": op} if op == "description" else {"op": op, "of": "reach"}
        got = l9.query(state, q)
        require_equal(got["status"], "answer",
                      "the Layer-8 %r op stopped answering at cap 9, which "
                      "inheritance/l9's Layer-8 row gates as an identity" % (op,))
        require(got.get("provenance") is not None,
                "the Layer-8 %r op lost its tag at cap 9 — R9 clause 4 gave it "
                "one and R10 moves nothing at Layer 8" % (op,))
        require_equal(got.get("lineage"), l9.GENERATED,
                      "the Layer-8 %r op lost its `generated` lineage at cap 9"
                      % (op,))


# ---- 5. the engine reads nothing but its own state --------------------------

def trial_the_engine_reads_only_its_own_state_and_imports_no_corpus_or_trial():
    """`R10` clause 6(b)'s *"alone"*, which at an engine is STRUCTURAL.

    Clause 6(b) rules the cost in its own sentence and does not soften it: *"a
    source restriction is checkable and is not falsifiable by replay."* Stage A
    paid for that with a class-E **policy** whose source was scanned. An engine
    can do better than a policy, and the reason is the constitution rather than
    this session's care: `§2.5`'s whitelist and `§2.6`'s layering rule make
    `core/` unable to import a corpus, a trial or a generator at all, so the
    restriction is not a discipline anybody has to keep.

    Asserted by `ast` over the engine's own imports, in `R8` clause 1's class-E
    form, and asserted from the other side too: the emission is a function of the
    state ALONE, so two states that snapshot identically must emit identically
    even when they were reached by different routes — which is the half a run
    can break.
    """
    tree = ast.parse(open(ENGINE_SOURCE, "r", encoding="utf-8").read(),
                     filename=ENGINE_SOURCE)
    modules = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules.extend(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            modules.append(node.module or "")
    for name in modules:
        head = name.split(".")[0]
        require(head in ("hashlib", "dataclasses", "fractions", "core"),
                "core/layers/l9_birth.py imports %r. §2.5's whitelist is frozen "
                "and §2.6 forbids core to reach outside itself — which is what "
                "makes R10 clause 6(b)'s source restriction structural here and "
                "not a promise" % (name,))
    require(modules, "the engine imports nothing, so nothing was scanned")

    # The other half: same bytes, same emission, different route.
    b = _l9score.battery()
    fuel = b["fuels"][1]
    direct = l9.make_engine(9, fuel["budget_cap"])
    for payload in b["stream"][:fuel["events"]]:
        direct, _t = l9.ingest(direct, payload)
    detoured = l9.restore(l9.snapshot(direct))
    require_equal(l9.snapshot(detoured), l9.snapshot(direct),
                  "the round trip is not byte-identical (§5 L1)")
    require_equal(json.dumps(l9.query(detoured, {"op": l9.EMIT_OP}),
                             sort_keys=True, separators=(",", ":")),
                  json.dumps(l9.query(direct, {"op": l9.EMIT_OP}),
                             sort_keys=True, separators=(",", ":")),
                  "two states with identical bytes emitted different successors, "
                  "so the emission is a function of something other than the "
                  "state and `from the self-model ALONE` is false")


# ---- 6. the Stage-B defect, made un-widenable -------------------------------

def trial_the_inheritance_battery_binds_only_the_engine_under_test():
    """The Stage-C finding, given teeth so it cannot return or be widened.

    `inheritance/l9/t_inheritance.py`'s note of 2026-08-10 records it: six rows
    passed the engine to their scorers under the bare name **`l8`**, carried over
    unrenamed from `inheritance/l8`, whose local for the engine under test *is*
    `l8`. Every one of those trials calls `_engine()` on its first line, so until
    `trials/adapters/l9.py` existed each raised `SkipTrial` **before** the body
    ran — the standing checkpoint *humility green + ascension skipped* is, for
    this class, also *inheritance unexecuted*, and the twelve mocks
    `STAGE-B.md §5` ran were the ascension battery's.

    The repair was thirteen `ast`-located Name loads and nothing else. **This is
    what stops it being a licence**: a repair a later session can widen behind
    the same word is not a repair, so the property is asserted rather than
    promised — this file contains **no** bare `l8` load, and every engine
    argument in it is the name `_engine()` binds. A rename that regressed, or a
    "repair" that reached past a name into a clause, goes red here.
    """
    source = open(INHERITANCE, "r", encoding="utf-8").read()
    tree = ast.parse(source, filename=INHERITANCE)

    stray = [n.lineno for n in ast.walk(tree)
             if isinstance(n, ast.Name) and n.id == "l8"
             and isinstance(n.ctx, ast.Load)]
    require_equal(stray, [],
                  "inheritance/l9/t_inheritance.py loads the bare name `l8` at "
                  "line(s) %r. That name is not bound in this module — the "
                  "Stage-B defect was thirteen such loads and every trial "
                  "carrying one raised NameError the moment an engine existed"
                  % (stray,))

    bound = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and \
                isinstance(node.targets[0], ast.Name) and \
                isinstance(node.value, ast.Call) and \
                isinstance(node.value.func, ast.Name) and \
                node.value.func.id == "_engine":
            bound.add(node.targets[0].id)
    require_equal(sorted(bound), ["l9"],
                  "the inheritance battery binds `_engine()` to %r. One name, "
                  "and it is the engine under test — the defect was a second "
                  "name that was never bound at all" % (sorted(bound),))

    # The calls whose FIRST argument is an engine, declared rather than assumed:
    # a scorer module also carries functions taking rows, figures or a profile
    # first (`_l6score.score(rows, …)`, `_l8score.assert_denominator_declared`,
    # `permille`), and a scan that treated those as engine arguments would be
    # asserting a property nobody holds. This list is the surface the defect
    # touched plus the sites that were already right.
    engine_first = {
        "_fresh", "_replay_in_budget",
        "_l2score.ingest_store", "_l2score.score", "_l3score.score",
        "_l4score.score", "_l5score.replay", "_l5score.score",
        "_l6score.replay", "_l6score.observe", "_l7score.replay",
        "_l7score.observe", "_l7score.promotion_ladder", "_l8score.measure",
    }
    engine_args = 0
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not node.args:
            continue
        target = node.func
        called = None
        if isinstance(target, ast.Attribute) and \
                isinstance(target.value, ast.Name):
            called = "%s.%s" % (target.value.id, target.attr)
        elif isinstance(target, ast.Name):
            called = target.id
        if called not in engine_first:
            continue
        first = node.args[0]
        require(isinstance(first, ast.Name) and first.id in bound,
                "line %d: %s receives %r as its engine. Every engine-taking "
                "scorer in this class must be handed the engine `_engine()` "
                "bound, or the row is grading something other than the layer "
                "under test"
                % (node.lineno, called,
                   getattr(first, "id", type(first).__name__)))
        engine_args += 1
    require(engine_args >= 24,
            "only %d engine arguments were checked, against the 24 this class "
            "carries — the scan is not reaching the call sites, and the defect "
            "it exists for was thirteen of them" % (engine_args,))
