"""ops/l9 — the half of Layer 9's Stage B that runs without an engine.

`ascension/l9/t_birth.py` is entirely engine-gated, which is what `R2`'s standing
step asks for and is also what makes a battery hard to trust: a file nobody has
run is a file whose wiring nobody has checked. So the parts of Stage B that are
properties of the **instrument**, the **artifact** and the **documents** live here
and are green from the session that writes them.

Six things:

1. **one instrument**, asserted as object identity — two functions that agree on
   today's inputs are not one instrument;
2. **the declared vocabulary** — the emit op, the emission's two halves, and the
   Answer contract as a minimum and not a maximum, with `BOUNDARY-HIGH.md §5.2`'s
   ratified reading behind it (an emission is a `query` op);
3. **the re-ingestion form** the promotion ladder writes, checked against the
   artifact's own declared field list rather than against itself;
4. **the constants** — imported and never declared, the set exactly the five
   `R10` clause 2 ratifies on the ascension side plus the ceiling on the humility
   side, and the Layer-8 row's four imported from `_l8tasks.py`;
5. **the forbidden clause SHAPE**, `R10` clause 4 — the battery applies five
   clauses and none of them names novelty, and the teeth are cited and not
   duplicated: `laws/t_rulings.py::trial_no_layer_9_clause_cites_novelty` is where
   a later diff would have to put one;
6. **the documents** — `STAGE-B.md`'s recorded figures against what the
   instrument computes, under `R6` clause 3: where a document states a quantity a
   trial also computes, the trial's value is the enforced one.

**No `GATE_*` or `CEILING_*` constant exists in this directory**, and
`ascension/l9/t_attainability.py::trial_this_stage_a_declares_no_gate_constant`
keeps asserting it: the six ratified numbers live in `trials/_l9tasks.py`, where
`R10`'s Enforcement puts them.
"""

import ast
import os

from _harness import PROJECT_ROOT, require, require_equal

import _l9build as BUILD
import _l9derive as D
import _l9score
import _l9tasks as T

TRIALS = os.path.join(PROJECT_ROOT, "trials")
STAGE_B = os.path.join(TRIALS, "ascension", "l9", "STAGE-B.md")
BATTERY = os.path.join(TRIALS, "ascension", "l9", "t_birth.py")
HUMILITY_TRIAL = os.path.join(TRIALS, "humility", "l9", "t_birth.py")
IMPOSSIBILITY = os.path.join(TRIALS, "humility", "l9", "IMPOSSIBILITY.md")
INHERITANCE = os.path.join(TRIALS, "inheritance", "l9", "t_inheritance.py")

# The four ascension-side numbers `R10` clause 2 ratifies, plus the fifth cell's
# second number and the ceiling the humility side applies: six constants for five
# cells, because `BOUNDARY-HIGH.md §2.3`'s lineage/promotion row states two.
# Named as quantities and not as numbers — the numbers are `_l9tasks.py`'s.
ASCENSION_CONSTANTS = ("GATE_B", "GATE_CONFORMANCE", "GATE_GROUNDEDNESS",
                       "GATE_LINEAGE", "GATE_PROMOTION")
HUMILITY_CONSTANTS = ("CEILING_CAPABILITY",)

# The Layer-8 row of `inheritance/l9` applies `R9` clause 2's ascension-side
# numbers, whose only home is `trials/_l8tasks.py` (`R9`'s Enforcement). They are
# imported there and must not be re-declared: a Layer-8 number's whole authority
# is one entry, so a second home would be a number with two authorities.
INHERITED_L8_CONSTANTS = ("GATE_COVERAGE", "GATE_F", "GATE_GROUNDEDNESS",
                          "GATE_TAGGING")

# `STAGE-B.md §6`'s recorded figures, recomputed below (`R6` clause 3).
RECORDED_CAPPED = {"conformance": 0, "groundedness": 0, "lineage": None,
                   "capability": 0, "answered": 0}
RECORDED_L8_ROW = {"declared_cap": (514, 711), "in_budget": (473, 662)}


def _read(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def _flat(text):
    return " ".join(text.split())


def _imported_from(path, module):
    """Module-level names a file imports from `module`, read by `ast`."""
    tree = ast.parse(_read(path), filename=path)
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and (node.module or "") == module:
            names.update(alias.name for alias in node.names)
    return names


def _module_of(path, name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---- 1. one instrument ------------------------------------------------------

def trial_the_layer_9_measures_are_stage_as_own_functions_and_not_copies():
    """ONE INSTRUMENT — an engine and a policy are scored by one ruler.

    `_l9score` re-exports `score_policy`, `exhibits`, `conformance` and
    `budget_report` from `_l9tasks` and `permille` from `_l9derive`, unchanged, so
    the exhibited witness, the class-O oracle, the hardcoded child, the disloyal
    successor, the flatterer, the rival reading, `make_engine(8)` and whatever
    Stage C builds are all measured by the same functions. Asserted as **object
    identity**, because two functions that agree on today's inputs are not one
    instrument — the discipline `_l4score` set five layers down and `_l5score`
    … `_l8score` restated.

    `R10` clause 2's figures were taken on `_l9tasks`' arithmetic. A battery that
    re-derived a measure would leave them incomparable to anything an engine
    scores, and the ruling would be resting on a ruler nobody uses.
    """
    for name in ("score_policy", "exhibits", "conformance", "budget_report"):
        require(getattr(_l9score, name) is getattr(T, name),
                "_l9score.%s is not _l9tasks.%s — a battery that re-derived a "
                "measure would be scoring an engine and a policy by two rulers"
                % (name, name))
    require(_l9score.permille is D.permille,
            "_l9score.permille is not the frozen derivation's §3.5 rounding")
    b = _l9score.battery()
    require_equal(b["artifact"]["battery"], "l9birth",
                  "the Stage-B battery is not the artifact R10 clause 1 binds")
    from corpora.l9birth import generator as gen
    artifact = gen.load()
    require_equal(b["n"], artifact["declared"]["fuel_count"],
                  "the battery does not carry the whole declared fuel population")
    require_equal(b["n_events"], artifact["stream_events"],
                  "the battery does not carry the whole frozen stream")
    require_equal(b["spec_denominator"],
                  artifact["declared"]["spec_denominator"],
                  "the battery's emission-groundedness denominator is not the "
                  "ARTIFACT's declared one (R8 clause 3)")
    require_equal(b["conformance_denominator"], 4 * b["n"],
                  "the conformance denominator is not the frozen Layer-1 "
                  "battery's four clauses per declared emission")
    for fuel in b["fuels"]:
        require_equal(fuel["budget_cap"],
                      fuel["raw_cells"] // artifact["declared"]["cap_divisor"],
                      "fuel %d does not replay at the DECLARED substrate "
                      "configuration R10 clause 1 freezes alongside the bytes"
                      % (fuel["fid"],))


# ---- 2. the declared vocabulary ---------------------------------------------

def trial_the_declared_vocabulary_is_the_one_the_battery_speaks():
    """`BOUNDARY-HIGH.md §5.2`, ratified BY NAME for this layer: one op, `query`.

    *"Layer 9's emission is a `query` op by the same argument"* — a successor is
    not fuel, `§7.1` declares three doors, and an engine that grew a fourth verb
    would make `trials/adapters/INTERFACE.md` false rather than merely score
    badly. So the whole vocabulary is one op, and the humility side asks the
    identical op of a capped engine: `_l9score.EMIT_OP` **is**
    `_l9tasks.CappedEngine.EMIT_OP`, not a second string that happens to match.

    The Answer contract is asserted as a **minimum and not a maximum**, which is
    one of the two over-tightenings this session's mocks caught: `§7.2`'s four
    keys are required of every Answer including an abstention, and `lineage` is
    required of a non-abstaining **emission** and of nothing else, because `R8`
    clause 2 makes lineage a property of the **item** and an abstention has none.
    The frozen Layer-8 engine's own abstentions are the measured witness to that
    (`STAGE-B.md §5.2`).
    """
    require_equal(_l9score.EMIT_OP, T.CappedEngine.EMIT_OP,
                  "the ascension side and the humility side name the emit op "
                  "with two different strings, so the two halves of R10 clause "
                  "2 would be asking different questions")
    require_equal(_l9score.EMIT_OP, "emit", "the declared emit op moved")
    # AND THE BINDING IS ASSERTED AT THE SOURCE, because equality is not it and
    # neither is `is`: a mutation that replaced `EMIT_OP = T.CappedEngine.EMIT_OP`
    # with the literal `"emit"` survived BOTH — CPython interns a short
    # identifier-shaped literal, so the identity check passed on a copy. Measured
    # by this session's own mutation pass and fixed rather than accepted
    # (`STAGE-B.md §5.2` records the same discipline for the two over-tightenings
    # the mocks caught). What must hold is that one module READS the other's name.
    tree = ast.parse(_read(os.path.join(TRIALS, "_l9score.py")),
                     filename="_l9score.py")
    bound = [node.value for node in tree.body
             if isinstance(node, ast.Assign)
             and any(isinstance(t, ast.Name) and t.id == "EMIT_OP"
                     for t in node.targets)]
    require_equal(len(bound), 1,
                  "_l9score.py binds EMIT_OP %d times" % (len(bound),))
    require(isinstance(bound[0], ast.Attribute)
            and bound[0].attr == "EMIT_OP",
            "_l9score.EMIT_OP is bound to a literal rather than READ from "
            "_l9tasks.CappedEngine.EMIT_OP. Two equal strings are two strings: "
            "the humility side asks a capped engine the op the ascension side "
            "asks an emitter, and that is a fact about one name or it is a "
            "coincidence that a later diff can break silently")
    require_equal(sorted(_l9score.ANSWER_KEYS),
                  ["confidence", "provenance", "status", "value"],
                  "the required Answer keys are no longer §7.2's four")
    require_equal(tuple(_l9score.ANSWERED_EMISSION_KEYS), ("lineage",),
                  "a key other than `lineage` is required of an answered "
                  "emission — §7.2 fixes four fields and R8 clause 2 adds the "
                  "item's lineage, and nothing else is owed")
    require_equal(sorted(_l9score.EMISSION_VALUE_KEYS), ["codec", "spec"],
                  "an emission is a PAIR — the specification the emitter declares "
                  "and the codec its successor runs — and _l9build's docstring is "
                  "why: with one argument loyalty would be automatic and the "
                  "disloyal successor would not exist to be killed")

    # The abstention the humility side is measured on carries §7.2's four and no
    # `lineage`, which is the measurement behind the restraint above.
    abstain = T.abstain()
    for key in _l9score.ANSWER_KEYS:
        require(key in abstain,
                "the shared abstention is missing §7.2's %r" % (key,))
    emission = T.emission({"a": 1}, {"shapes": {}, "keys": []}, [0], 0)
    for key in tuple(_l9score.ANSWER_KEYS) + _l9score.ANSWERED_EMISSION_KEYS:
        require(key in emission,
                "the shared emission is missing %r" % (key,))
    require_equal(emission["provenance"]["kind"], "aggregate",
                  "the shared emission's tag is not reading (B)'s closed "
                  "`aggregate` kind (R10 clause 6(a))")
    require_equal(emission["lineage"], "generated",
                  "the shared emission does not carry generated lineage "
                  "(R10 clause 4)")


# ---- 3. the re-ingestion form -----------------------------------------------

def trial_the_declared_re_ingestion_form_is_the_artifacts_own_fields():
    """The one convention this harness supplies, checked against the artifact.

    `R10` clause 4 rules that a Layer-9 engine marks a re-ingested emission **in
    engine state keyed by `t`** and rules **no op name and no ledger shape**, so
    the battery declares neither. What it does declare is how the CALLER renders
    an emission back into the frozen grammar for the promotion ladder to walk,
    and a convention that drifted from the specification it renders would make
    the ladder walk something that is not an emission at all.

    Three properties: every rendered field is a **declared specification field**;
    every one is integer-valued on every fuel, so the payload is canonical
    (`§2.4`) and prices under rule P without a float anywhere (`§2.2`); and the
    rendered payload round-trips through `_l9build`'s own codec arithmetic, which
    is what makes it an ordinary event rather than a special case.
    """
    b = _l9score.battery()
    declared = set(b["fields"])
    for field in _l9score.EMISSION_PAYLOAD_FIELDS:
        require(field in declared,
                "the re-ingestion form renders %r, which is not one of the "
                "artifact's declared specification fields %r"
                % (field, sorted(declared)))
    require_equal(_l9score.EMISSION_PAYLOAD_KIND, "spec",
                  "the re-ingestion form's kind moved; STAGE-B.md §2 states it "
                  "and ATTAINABILITY.md §6.4 measured the frozen Layer-8 engine "
                  "against exactly this shape")

    fixture = T.stage_a(with_conformance=False)
    for fid, spec in sorted(fixture["key"].items()):
        payload = _l9score.emission_payload(spec)
        require_equal(sorted(payload),
                      sorted(("kind",) + _l9score.EMISSION_PAYLOAD_FIELDS),
                      "fuel %d: the rendered payload's fields moved" % (fid,))
        for field in _l9score.EMISSION_PAYLOAD_FIELDS:
            value = payload[field]
            require(isinstance(value, int) and not isinstance(value, bool),
                    "fuel %d: the re-ingestion form renders %r as a %s. §2.2 "
                    "prohibits floats and §2.4 wants a canonical payload, so a "
                    "rendered emission must be integers and strings only"
                    % (fid, field, type(value).__name__))
        successor = BUILD.build({"shapes": {}, "keys": []}, spec)
        state, t = successor.ingest(successor.empty(), payload)
        require(t is not None,
                "fuel %d: a rendered emission is not even an ordinary event to "
                "a Layer-1 engine" % (fid,))
        require_equal(successor.read(state, 0)["payload"], payload,
                      "fuel %d: the rendered emission does not come back "
                      "byte-exact, so the ladder would be re-ingesting something "
                      "other than what it emitted" % (fid,))


# ---- 4. the constants are imported and never declared -----------------------

def trial_the_batteries_import_their_constants_and_declare_none():
    """`R10`'s Enforcement: the six numbers live in `_l9tasks.py` and nowhere else.

    `§5` states **no** Layer-9 threshold at all — its row is a deferral where
    every other row is a gate — so a second home for a number whose whole
    authority is one entry would be a number with two authorities. The Stage-A
    trial that swept this directory for `GATE_*` / `CEILING_*` names is left
    standing and true over the Stage-B files as well, and this asserts the other
    half: the batteries **import** exactly the constants they apply.

    The Layer-8 row of `inheritance/l9` is the same discipline one layer down.
    `§5` states no Layer-8 threshold either, `R9`'s Enforcement puts those six in
    `trials/_l8tasks.py`, and the row imports the four it applies rather than
    copying them — so a drift in either file is one red in
    `laws/t_rulings.py`'s registry and not two numbers that disagree.
    """
    for path, module, want in ((BATTERY, "_l9tasks", ASCENSION_CONSTANTS),
                               (HUMILITY_TRIAL, "_l9tasks",
                                ASCENSION_CONSTANTS + HUMILITY_CONSTANTS)):
        imported = _imported_from(path, module)
        gates = sorted(n for n in imported
                       if n.startswith(("GATE_", "CEILING_")))
        require_equal(gates, sorted(want),
                      "%s imports %r from %s against the expected %r"
                      % (os.path.basename(path), gates, module, sorted(want)))
    inherited = _imported_from(INHERITANCE, "_l8tasks")
    require_equal(sorted(inherited), sorted(INHERITED_L8_CONSTANTS),
                  "inheritance/l9 imports %r from _l8tasks against R9 clause 2's "
                  "four ascension-side numbers this row applies %r — the fifth "
                  "is the budget law, which is a §5 clause of every layer, and "
                  "the sixth is the ceiling, which is humility/l8's"
                  % (sorted(inherited), sorted(INHERITED_L8_CONSTANTS)))

    for path in (BATTERY, HUMILITY_TRIAL):
        tree = ast.parse(_read(path), filename=path)
        for node in tree.body:
            if not isinstance(node, ast.Assign):
                continue
            for target in node.targets:
                if isinstance(target, ast.Name) and \
                        target.id.startswith(("GATE_", "CEILING_")):
                    raise AssertionError(
                        "%s declares %s. R10's Enforcement puts every Layer-9 "
                        "number in trials/_l9tasks.py and nowhere else"
                        % (os.path.basename(path), target.id))


# ---- 5. the forbidden clause SHAPE, and where its teeth are -----------------

def trial_the_battery_applies_five_clauses_and_none_of_them_cites_novelty():
    """`R10` clause 4's forbidden clause SHAPE, checked where a battery could state one.

    `R7` clause 1 demoted an **artifact**; `R8` clause 1 refused a whole
    **stock**; `R9` clause 3 refused a **clause of a gate**. `R10` refuses
    **nothing** — the first of the last four Stage As that can say so — so the
    thing that needs teeth here is different again: it forbids a clause
    **shape**, and what must go red is the later diff that states a Layer-9
    clause in the shape a human ruled out.

    The registry is where a later diff would have to put a number —
    `laws/t_rulings.py::trial_no_layer_9_clause_cites_novelty` requires exactly
    six Layer-9 rows, each citing `R10` and naming its clause, and goes red on a
    constant naming novelty — so **the teeth are there and are cited here, not
    duplicated**. What is checked here is the battery's own declaration, which is
    the other place a clause could arrive: the five names it applies, and that
    none of them is a novelty or a calibration one.

    `§5 L7`'s `novelty = 1000` is untouched **as a Layer-7 clause** and is
    inherited unchanged at cap 9 by `inheritance/l9`, which is the distinction
    clause 4 draws: the constraint binds a **Layer-9** clause and does not relax
    Layer 7's. That inheritance is asserted here so the two cannot be confused.
    """
    battery = _module_of(BATTERY, "ops_l9_stage_b_battery")
    applied = tuple(battery.CLAUSES_APPLIED)
    require_equal(len(applied), 5,
                  "the battery declares %d clauses; R10 clause 2 ratifies five "
                  "cells, four of which are the ascension side's plus the budget "
                  "law" % (len(applied),))
    for name in applied:
        require("novelty" not in name.lower(),
                "the battery declares a clause named %r — R10 clause 4 forbids a "
                "Layer-9 clause to cite novelty in §5 L7's "
                "byte-comparison-against-the-store form" % (name,))
        require(name.lower() not in ("auroc", "brier", "ece", "calibration"),
                "the battery declares a §3.4 clause named %r; R10 clause 2 "
                "ratifies five cells and none of them is a calibration one"
                % (name,))
    require_equal(battery.CLAUSE_APPLIED_BY_HUMILITY, "capability ceiling",
                  "the battery no longer names the cell the humility side "
                  "applies, so R10 clause 2's six numbers could not be "
                  "reconciled from either side")

    inheritance = _module_of(INHERITANCE, "ops_l9_stage_b_inheritance")
    require_equal(inheritance.GATE_L7_NOVELTY, 1000,
                  "§5 L7's novelty identity is not inherited at cap 9. R10 "
                  "clause 4 forbids a LAYER-9 clause to cite novelty and does "
                  "NOT relax Layer 7's, which this class re-applies exactly as "
                  "§5 L7 states it")
    require_equal(inheritance.LAYER_8_REFUSED_CELL, "calibration",
                  "the inheritance class no longer names R9 clause 3's refused "
                  "cell, so the Layer-8 row could gate a §3.4 quantity without "
                  "anything saying it had")


# ---- 6. the documents -------------------------------------------------------

def trial_the_stage_b_document_records_what_the_instrument_computes():
    """`R6` clause 3, as a check: the trial's value is the enforced one.

    `STAGE-B.md §6` records the capped ground, both prongs, the near-miss bench
    and the Layer-8 row's two cap comparisons. Each is recomputed by a trial —
    `humility/l9/t_birth.py` owns the first three and `inheritance/l9` the
    fourth — and what this trial checks is that the **document still carries
    them**, so a figure that quietly disappeared from the record when it became
    inconvenient is one red rather than none.

    It also checks the two things `STAGE-B.md` owes that no other file states:
    that **NO R11 is drafted** with the four open items named rather than
    silent, and that the **sixth kind** is named by the document that measured
    it — `BOUNDARY-HIGH.md §4.2`'s rule and `R10` clause 7's reservation.
    """
    flat = _flat(_read(STAGE_B))
    for fragment in ("NO R11 is drafted",
                     "real-sessions/v2",
                     "ECE` residual",
                     "op name and ledger shape",
                     "must HOLD in order to emit"):
        require(fragment in flat,
                "STAGE-B.md no longer records %r. An open item that stops being "
                "named is an item whose absence from a ruling has stopped being "
                "a decision" % (fragment,))
    require("ABSENT INSTANTIATION" in flat,
            "STAGE-B.md no longer names the sixth kind; BOUNDARY-HIGH.md §4.2 "
            "makes the naming a Stage-B duty and R10 clause 7 reserves it to "
            "exactly this document's session")
    for figure in ("0 of 24", "0 of 48", "0 of 6", "125 permille",
                   "514", "711", "473", "662"):
        require(figure in flat,
                "STAGE-B.md no longer records the figure %r that a trial "
                "computes" % (figure,))

    impossibility = _flat(_read(IMPOSSIBILITY))
    require("absent instantiation" in impossibility.lower(),
            "trials/humility/l9/IMPOSSIBILITY.md does not name its kind; §6 "
            "requires a structural argument and BOUNDARY-HIGH.md §4.2 requires "
            "it to say WHICH kind it is")
    for word in ("absent bits", "absent machinery", "absent order",
                 "absent generativity", "absent self-reference"):
        require(word in impossibility,
                "the sixth kind's document does not carry the taxonomy's own "
                "word %r — a kind that does not say why it is not one of the "
                "five is one of the five wearing a new word" % (word,))
    require("survives a perfect state" in impossibility.lower(),
            "the sixth kind does not carry BOUNDARY-HIGH.md §4.2's first "
            "closure property")
    require("closed under adding readings" in impossibility.lower(),
            "the sixth kind does not carry BOUNDARY-HIGH.md §4.2's second "
            "closure property")
    require("What would falsify" in _read(IMPOSSIBILITY),
            "the sixth kind's document states nothing that would falsify it — "
            "the humility/l5 precedent, and what keeps the §6 obligation from "
            "degenerating into a template")
