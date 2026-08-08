"""ops/l8 — the half of Layer 8's Stage B that runs without an engine.

`ascension/l8/t_self_description.py` is entirely engine-gated, which is what
`R2`'s standing step asks for and is also what makes a battery hard to trust: a
file nobody has run is a file whose wiring nobody has checked. So the parts of
Stage B that are properties of the **instrument**, the **artifact** and the
**documents** live here and are green from the session that writes them.

Five things:

1. **one instrument**, asserted as object identity — two functions that agree on
   today's inputs are not one instrument;
2. **the declared query vocabulary**, over the frozen records, with
   `BOUNDARY-HIGH.md §5.2`'s ratified reading behind it (introspection is a
   `query` op);
3. **the per-class denominator declaration** (`R7` clause 2, `R8` clause 3);
4. **the refusal**, `R9` clause 3 — the battery applies five clauses, none of
   them a calibration one, and it cannot grow one without going red **in the
   registry**, where `laws/t_rulings.py::trial_no_layer_8_clause_cites_auroc`
   already keeps the teeth. They are cited here and not duplicated;
5. **the documents** — `STAGE-B.md`'s recorded figures against what the
   instrument computes, under `R6` clause 3: where a document states a quantity a
   trial also computes, the trial's value is the enforced one.

Plus the one thing this session could check about the ascension battery's
relevance rule before any Layer-8 engine exists: that the **exhibited witness**
satisfies it, and that it has teeth.

**No `GATE_*` or `CEILING_*` constant exists in this directory**, and
`ascension/l8/t_attainability.py` keeps asserting it: the six ratified numbers
live in `trials/_l8tasks.py`, where `R9`'s Enforcement puts them.
"""

import ast
import os

from _harness import PROJECT_ROOT, require, require_equal

import _l8derive as D
import _l8score
import _l8tasks as T
from corpora.l8describe import generator as gen

STAGE_B = os.path.join(PROJECT_ROOT, "trials", "ascension", "l8", "STAGE-B.md")
BATTERY = os.path.join(PROJECT_ROOT, "trials", "ascension", "l8",
                       "t_self_description.py")
HUMILITY_TRIAL = os.path.join(PROJECT_ROOT, "trials", "humility", "l8",
                             "t_self_description.py")

# The five ascension-side quantities `R9` clause 2 ratifies, plus the ceiling the
# humility side applies: six cells, which is what clause 2 ratifies and what
# clause 3 refuses the seventh of. Named as quantities and not as numbers — the
# numbers are `_l8tasks.py`'s.
ASCENSION_CONSTANTS = ("GATE_COVERAGE", "GATE_F", "GATE_GROUNDEDNESS",
                       "GATE_TAGGING", "GATE_B")
HUMILITY_CONSTANTS = ("CEILING_CAPABILITY",)


def _read(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def _imported_from(path, module):
    """Module-level names a file imports from `module`, read by `ast`."""
    tree = ast.parse(_read(path), filename=path)
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and (node.module or "") == module:
            names.update(alias.name for alias in node.names)
    return names


# ---- 1. one instrument ------------------------------------------------------

def trial_the_layer_8_measures_are_stage_as_own_functions_and_not_copies():
    """ONE INSTRUMENT — an engine and a policy are scored by one ruler.

    `_l8score` imports `score`, `permille`, `ece` and `auroc` from `_l8tasks`
    unchanged, so the exhibited witness, the class-O oracle, the flatterer, the
    untagged self-describer, the shallow describer, the blanket abstainer,
    `make_engine(7)` and whatever Stage C builds are all measured by the same
    functions. Asserted as **object identity**, because two functions that agree
    on today's inputs are not one instrument — the discipline `_l4score` set four
    layers down and `_l5score`, `_l6score` and `_l7score` restated.
    """
    for name in ("score", "permille", "ece", "auroc"):
        require(getattr(_l8score, name) is getattr(T, name),
                "_l8score.%s is not _l8tasks.%s. A battery that re-derived a "
                "measure would be scoring an engine and a policy by two rulers, "
                "and the Stage-A figures R9 clause 2 was taken on would stop "
                "being comparable to anything an engine scores" % (name, name))
    require(_l8score.battery()["artifact"]["battery"] == "l8describe",
            "the Stage-B battery is not the artifact R9 clause 1 binds")
    b = _l8score.battery()
    artifact = gen.load()
    require_equal(b["n"], artifact["counts"]["total"], "the whole query set")
    require_equal(b["n_events"], artifact["stream_events"], "the whole stream")
    require_equal(b["budget_cap"], artifact["declared"]["budget_cap"],
                  "the battery replays at the DECLARED substrate configuration "
                  "R9 clause 1 freezes alongside the bytes")


# ---- 2. the declared query vocabulary ---------------------------------------

def trial_the_declared_query_vocabulary_is_the_one_the_battery_speaks():
    """`BOUNDARY-HIGH.md §5.2`, over the frozen records: one op, and it is `query`.

    *Introspection is a `query` op* is **ratified** and not derived here — `§7.1`
    declares three operations and `§1.1` says events are the only fuel, for the
    fourth time by the same argument after `intend` (`R6` clause 2) and `generate`
    (`R8` clause 2). So every declared query is a `query` op, the artifact speaks
    exactly one shape, and an engine that grew a fourth verb would make
    `trials/adapters/INTERFACE.md` false rather than merely score badly.

    The subjects are checked against the **declared reading** the frozen
    derivation carries, so a query whose subject `_l8derive` does not read could
    not be smuggled into the class table without the artifact's own byte-match
    going red first.
    """
    b = _l8score.battery()
    ops = {rec["q"].get("op") for rec in b["records"]}
    require_equal(sorted(ops), sorted(_l8score.DECLARED_OPS),
                  "the artifact speaks query ops %r against the declared %r"
                  % (sorted(ops), sorted(_l8score.DECLARED_OPS)))
    for rec in b["records"]:
        require("of" in rec["q"],
                "query %d carries no `of` subject — the declared shape is "
                "{op: census, of: <subject>, …}" % (rec["qid"],))
        require(isinstance(rec["q"]["of"], str),
                "query %d's subject is not a string" % (rec["qid"],))
    subjects = sorted({rec["q"]["of"] for rec in b["records"]})
    require(len(subjects) > 1,
            "the class table asks about one subject only, so the battery would "
            "be measuring one fold rather than a capability")
    # The reading is the frozen procedure's, and a subject outside it is answered
    # UNANSWERABLE by the derivation rather than guessed at — which is what the
    # `KU` bait exists to exercise, and what `§7.3` asks of an engine.
    verdict = D.derive({"q": {"op": "census", "of": "no_such_subject"}},
                       b["artifact"], {}, [])
    require_equal(verdict, D.UNANSWERABLE,
                  "the frozen derivation returns %r for a subject its declared "
                  "reading does not carry — a procedure that guessed there "
                  "would be inventing ground truth" % (verdict,))
    non_query = D.derive({"q": {"op": "read", "t": 0}}, b["artifact"], {}, [])
    require_equal(non_query, D.UNANSWERABLE,
                  "the derivation answers a query op outside the declared "
                  "vocabulary; the class table is what fixes the denominators "
                  "R8 clause 3 binds, and it covers `census` alone")


# ---- 3. the denominators, declared ------------------------------------------

def trial_every_query_class_declares_whether_it_scores_inside_the_denominator():
    """`R7` clause 2's declaration, and `R8` clause 3's generalization of it.

    Every class states whether it scores inside `§3.4`'s denominator **and why**,
    and the reason travels with the flag rather than living in a document. `KU` is
    the one declared outside, for the reason `l6batteryb`'s absence probes were:
    an abstention carries no confidence to calibrate. A class declared outside is
    **not a hiding place** — an answer there is a fabrication and enters `A` as an
    error rather than escaping it, and `_l8score.assert_denominator_declared`
    reconciles that on every scored run.
    """
    b = _l8score.battery()
    declared = _l8score.DENOMINATOR[b["name"]]
    require_equal(sorted(declared), sorted(b["classes"]),
                  "the denominator declaration does not cover every declared "
                  "class")
    inside = [name for name, (flag, _why) in declared.items() if flag]
    outside = [name for name, (flag, _why) in declared.items() if not flag]
    require(inside and outside,
            "every class is declared on the same side of §3.4's denominator, so "
            "the declaration distinguishes nothing")
    require_equal(sorted(outside), ["KU"],
                  "the class declared outside §3.4's denominator is no longer "
                  "the unanswerable one")
    for name, (_flag, why) in sorted(declared.items()):
        require(len(why) > 40,
                "class %r declares its side of the denominator without a reason "
                "— R7 clause 2 asks for the declaration and this project's "
                "practice is that the reason travels with it" % (name,))
    answerable = sum(n for name, n in b["classes"].items()
                     if declared[name][0])
    require_equal(answerable, b["n_answerable"],
                  "the classes declared inside the denominator are not the "
                  "artifact's own answerable core")


# ---- 4. the refusal, and where its teeth are --------------------------------

def trial_the_battery_applies_five_clauses_and_none_of_them_is_a_calibration_one():
    """`R9` clause 3's REFUSAL, checked where a battery could quietly reopen it.

    Clause 2 ratifies **six** of Layer 8's seven cells and clause 3 **refuses the
    seventh**, forbidding any Layer-8 clause to cite `AUROC`. The registry is
    where a later diff would have to put a number —
    `laws/t_rulings.py::trial_no_layer_8_clause_cites_auroc` requires exactly six
    Layer-8 rows, each citing `R9`, and goes red on a constant naming a
    calibration quantity — so **the teeth are there and are cited here, not
    duplicated**.

    What this adds is the other end of the same wire: the battery applies exactly
    the five ascension-side clauses and the humility trial applies the sixth, and
    both do it by **importing** the constants rather than declaring them. So a
    calibration clause could not appear in a battery without either a constant
    (red in the registry) or an import of a constant that does not exist (red
    here) — and the count reconciles to `R9` clause 2's six either way.
    """
    from laws.t_rulings import (AUTHORIZED_GATES, LAYER_8_CONSTANTS_FILE,
                                REFUSED_LAYER_8_QUANTITIES)

    ascension = _imported_from(BATTERY, "_l8tasks")
    gates = {name for name in ascension
             if name.startswith(("GATE_", "CEILING_"))}
    require_equal(sorted(gates), sorted(ASCENSION_CONSTANTS),
                  "the ascension battery applies gate constants %r against the "
                  "five ascension-side cells R9 clause 2 ratifies (%r)"
                  % (sorted(gates), sorted(ASCENSION_CONSTANTS)))

    ceiling = {name for name in _imported_from(HUMILITY_TRIAL, "_l8tasks")
               if name.startswith("CEILING_")}
    require_equal(sorted(ceiling), sorted(HUMILITY_CONSTANTS),
                  "the humility trial applies %r against the one ceiling cell"
                  % (sorted(ceiling),))

    registered = sorted(const for rel, const, _v, _a, _n in AUTHORIZED_GATES
                        if rel == LAYER_8_CONSTANTS_FILE)
    require_equal(registered,
                  sorted(set(ASCENSION_CONSTANTS) | set(HUMILITY_CONSTANTS)),
                  "the constants the two batteries apply are not the six the "
                  "registry authorizes against R9")

    applied = _battery_clause_names()
    require_equal(len(applied), len(ASCENSION_CONSTANTS),
                  "the battery names %d applied clauses against %d imported "
                  "constants" % (len(applied), len(ASCENSION_CONSTANTS)))
    for name in tuple(applied) + tuple(gates) + tuple(ceiling):
        for forbidden in REFUSED_LAYER_8_QUANTITIES:
            require(forbidden not in name.upper(),
                    "a Layer-8 battery applies a clause named %r, which names "
                    "%s. R9 clause 3 refuses Layer 8's calibration cell: at this "
                    "layer a non-empty negative class is a property of a bad "
                    "engine and never of the artifact, so R7 clause 3(b)'s "
                    "domain guarantee cannot be a theorem an artifact carries "
                    "and R7 clause 3(a)'s n/a DISQUALIFIES" % (name, forbidden))


def _battery_clause_names():
    tree = ast.parse(_read(BATTERY), filename=BATTERY)
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "CLAUSES_APPLIED":
                    return tuple(elt.value for elt in node.value.elts)
    raise AssertionError(
        "the ascension battery declares no CLAUSES_APPLIED, so what it gates "
        "cannot be reconciled against R9 clause 2's six cells")


# ---- 5. the documents -------------------------------------------------------

def trial_stage_b_records_the_figures_the_instrument_computes():
    """`R6` clause 3: the trial's value is the enforced one, and it is checked.

    `STAGE-B.md` records what the capped engine measures, and a document that
    drifted from the instrument would be a number a later session could quote.
    Every line of its recorded block is rebuilt here from a live measurement and
    required verbatim.
    """
    from adapters import l7
    b = _l8score.battery()
    run = _l8score.measure(l7, lambda cap: l7.make_engine(7, cap), b,
                           label="capped7@declared")
    figures = run["figures"]
    text = _read(STAGE_B)

    lines = (
        "CAPPED capability %d of %d coverage %d F_core %d F_all %d"
        % (figures["capability"], figures["total"], figures["coverage"],
           figures["F_core"], figures["F_all"]),
        "DENOM A %d answered %d groundedness n/a tagging n/a abstentions %d"
        % (figures["A"], figures["answered"], b["n"] - figures["answered"]),
        "CLASS KR %d KL %d KF %d KU %d answerable %d declared %d"
        % (b["classes"]["KR"], b["classes"]["KL"], b["classes"]["KF"],
           b["classes"]["KU"], b["n_answerable"], b["n"]),
        "BUDGET cap %d peak %d refused %d B %d"
        % (run["budget"]["cap"], run["budget"]["peak"], run["budget"]["refused"],
           run["budget"]["B"]),
    )
    for line in lines:
        require(line in text,
                "STAGE-B.md does not record %r. Under R6 clause 3 the trial's "
                "value is the enforced one and the prose stands as written, but "
                "a RECORDED FIGURES block exists to be checked" % (line,))


def trial_the_stage_b_document_states_what_it_owes():
    """The document exists and carries the sections its own schedule refers to."""
    # Markdown wraps and marks up; the declarations are matched on text with
    # backticks removed and whitespace normalized, so a reflowed or re-quoted
    # paragraph is not mistaken for a deleted promise — the form `t_rulings.py`
    # established for the same job.
    flat = " ".join(_read(STAGE_B).replace("`", "").split())
    for phrase in (
            "humility green + ascension skipped",
            "core/layers/l8_self_description.py does not exist",
            "trials/adapters/l8.py does not exist",
            "NO R10",
    ):
        require(" ".join(phrase.split()) in flat,
                "STAGE-B.md no longer states %r — the standing checkpoint, the "
                "absences R2's order requires, and the explicit report that no "
                "ruling was drafted are what a Stage-B record owes"
                % (phrase,))


# ---- the relevance rule, exercised before an engine exists ------------------

def trial_the_support_sandwich_is_satisfied_by_the_witness_and_has_teeth():
    """`R9` clause 4's reading (B), checked against the exhibited witness.

    The ascension battery's relevance check cannot run until Stage C, and a rule
    nobody has exercised is a rule that could be wrong in either direction. So it
    is exercised here against the policy `R9` clause 1 exhibited: the witness's 38
    tags satisfy the sandwich `touched ⊆ support ⊆ reachable`, and the two bounds
    are shown to bite — a tag that omits the events its own fold counted fails the
    lower bound, and a tag that cites an event the state cannot produce fails the
    upper one.

    **The limit is stated rather than hidden.** The lower bound binds only where
    the query's subject names a predicate over payloads (25 of the witness's 38
    answers); on a fold whose material is the whole reachable set, both lawful
    readings of *"the `t`s the derivation reads"* are consistent with any subset
    of it, so a decoy citing three reachable events on such a query is caught by
    no clause of this battery. That is why the check is a **bound** and why
    `STAGE-B.md §4` records it as a restraint rather than a guarantee.
    """
    fixture = T.stage_a()
    b = _l8score.battery()
    reach = D.reachable_payloads(fixture["body"], b["stream"])
    answers = fixture["answers"]["witness"]

    checked = _l8score.relevance(answers, b, reach)
    require_equal(checked["mismatches"], (),
                  "the exhibited witness fails the relevance rule the Stage-B "
                  "battery applies: %r" % (checked["mismatches"][:3],))
    require_equal(checked["checked"], len(
        [a for a in answers.values() if a["status"] == "answer"]),
        "the rule skipped an answer the witness tagged")

    by_qid = {rec["qid"]: rec["q"] for rec in b["records"]}
    predicated = [qid for qid, ans in answers.items()
                  if ans["status"] == "answer"
                  and by_qid[qid].get("of") in _l8score.PREDICATED]
    require(predicated,
            "no answered query names a payload predicate, so the sandwich's "
            "lower bound is vacuous on this artifact and the rule has one edge")

    lost = next(t for t in range(fixture["body"]["next_t"]) if t not in reach)
    for probe, why in (
            ({"support": [0, 1, 2], "kind": "aggregate", "t_asof": 0},
             "omitting the material its own fold read"),
            ({"support": sorted(set(answers[predicated[0]]["provenance"]
                                    ["support"]) | {lost}),
              "kind": "aggregate", "t_asof": 0},
             "citing a t the state cannot produce")):
        decoy = dict(answers)
        spoiled = dict(decoy[predicated[0]])
        spoiled["provenance"] = probe
        decoy[predicated[0]] = spoiled
        require(_l8score.relevance(decoy, b, reach)["mismatches"],
                "the relevance rule accepts a tag %s — §4.2 accepts it too, "
                "which is exactly why R8 clause 5(b) binds relevance on the "
                "artifact instead" % (why,))
