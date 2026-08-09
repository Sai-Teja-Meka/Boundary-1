"""humility/l8 — Layer 8 (Self-description) humility (BOUNDARY.md §6; R9 clause 2).

Runs Layer 8's **own** battery — `_l8score` over `corpora/l8describe` at the
artifact's declared substrate configuration, the same instrument and the same
artifact `ascension/l8/t_self_description.py` will be scored by — against the
capped engine `make_engine(layer_cap = 7)`, the Generation engine, through the
same generic interface (`§7`). The ratified ceiling is `R9` clause 2's:

```
capped (answered ∧ grounded ∧ tagged) ≤ 10 of 74
```

and the measurement is **0 of 74**, by arithmetic and not by margin. The
structural argument is `IMPOSSIBILITY.md`, and it is the **fifth kind** in the
ladder.

**GREEN this session, and that is the point of the split.** Pre-Layer-8,
`make_engine(7)` *is* the whole engine, so a capped run at 0 is the very fact the
gate needs Layer 8 for. The primary check runs against `adapters/l7` (present
since Layer 7 was claimed); an engine-gated confirmation against the Layer-8
engine *built and then capped to 7* skips until Stage C and then holds forever —
the shape `humility/l4`, `l5`, `l6` and `l7` all use.

## The ceiling's measure is `BOUNDARY-HIGH.md §4.1`'s, and it is NEVER `F`

`§5`'s Layer-8 row states the ceiling as *specified at Phase 3→4 gate*, so unlike
every layer below, the ceiling's **measure** was not stated even once and the
Phase 3→4 gate document had to define it:

> **A Layer-8 or Layer-9 humility ceiling is stated over a capability quantity
> whose numerator counts correct self-descriptions, and never over `F`.** An
> abstention contributes **nothing** to such a numerator.

The reason is measured here rather than assumed: `§3.0` pays an abstention
**100**, so the capped engine's `F_core` is **100** and the blanket abstainer's is
**100** — identical, and a ceiling in `F` would have been reading `§3.0`'s price
list rather than a capability. The denominator is the artifact's **declared
class, whole (74)**, so no engine can empty it — `R8` clause 3 applied to the
ceiling as well as to the gate, in clause 7's form.

## The `10` is READ, not left unread

`R8` clause 7's obligation, carried forward by `R9` clause 2: **10 of 74** means
*"fewer than ten simultaneously-answered, grounded and tagged self-descriptions"*
— a real quantity, against a witness that reaches **38** and a capped engine that
reaches **0 by arithmetic**: `§7.1` fixes three operations and Layer 8 adds none
(`BOUNDARY-HIGH.md §5.2`), so a capped engine meets Layer 8's own tasks with a
`query` it does not support and `§7.3` makes that a **scored abstention**. The
ceiling is therefore **loose and the measurement is real**, in exactly the sense
`R8` clause 7 ruled Layer 7's 50 to be: the 10 is slack for a *partially* capable
engine `§7.4` does not produce.

## Where the constants are, and why not here

`humility/l7` declared its own copy of `§5 L7`'s ceiling because `§5` states that
number and `laws/t_rulings.py` binds every copy of a `§5` number to its clause.
`§5` states **no** Layer-8 threshold at all — its row is a deferral where every
other row is a gate — so `R9`'s Enforcement puts all six ratified numbers in
`trials/_l8tasks.py` **and nowhere else**, and they are imported here. That is
not tidiness: `ascension/l8/t_attainability.py`'s Stage-A assertion that no
`GATE_*` / `CEILING_*` name exists under the Layer-8 trial directories is left
standing and true, and a constant declared here would have been a second home for
a number whose whole authority is one entry.
"""

from fractions import Fraction

from _harness import require, require_equal, try_import
from adapters import l7

import _l8score
import _l8tasks
from _l8tasks import CEILING_CAPABILITY, GATE_B, GATE_COVERAGE, GATE_F

CAPPED_LAYER = 7

ARTIFACT = "l8describe"

# What the capped engine measures on the binding artifact at its declared
# substrate configuration, recorded so a drift is one red.
#
#   capability   0 of 74     the ceiling's own measure (R9 clause 2)
#   coverage     0           over the ARTIFACT's declared class — a number, not n/a
#   groundedness n/a         over the ENGINE's own report — empty, and n/a
#   tagging      n/a         the same denominator, the same emptiness
#   F_core       100         §3.0's abstention floor, and not a capability
#   F_all        319         the ungated diagnostic: the 18 KU probes are
#                            correctly abstained on and score 1000 apiece
RECORDED_CAPPED = {
    "capability": 0,
    "coverage": 0,
    "groundedness": None,
    "tagging": None,
    "F_core": 100,
    "F_all": 319,
    "answered": 0,
    "A": 0,
}

# The same engine over the same stream with NOTHING evicted (`DEFAULT_BUDGET`),
# and a class-E policy over that engine's own snapshot bytes. Both prongs, per
# `R5` clause 4 — quoting only the flattering one is the omission that clause was
# written about.
RECORDED_PERFECT_STATE = {"capped": 0, "policy_coverage": 473,
                          "policy_capability": 35}
RECORDED_SAME_BYTES = {"policy_coverage": 514, "policy_capability": 38}

# The declared-class census, from the artifact's own class table.
DECLARED_CLASS = 74
ANSWERABLE_CORE = 56

def _battery():
    return _l8score.battery()


def _policy_over(body, key, b):
    """A class-**E** policy over a snapshot's own bytes, scored by one instrument.

    This is the measurement the whole structural argument turns on: the witness
    reads **the capped engine's own state** and nothing else — not the frozen
    stream's lost events, not the answer key, not the class table — so whatever it
    reaches is reachable from bytes the capped engine is holding at that moment.
    """
    from laws.t_provenance_schema import validate_provenance
    witness = _l8tasks.Witness(body, b["stream"])
    answers = _l8tasks.run_policy(witness, b["artifact"])
    return _l8score.score(answers, b["artifact"], key["strict"], key["world"],
                          key["ingested_max"], validate_provenance)


def _assert_ceiling(engine, mk, label):
    b = _battery()
    run = _l8score.measure(engine, mk, b, None, label=label)
    figures = run["figures"]

    require_equal(figures["total"], DECLARED_CLASS,
                  "%s: the declared introspection class is the ceiling's "
                  "denominator and it is the ARTIFACT's, so a battery cannot "
                  "shrink it" % (label,))
    require(figures["capability"] <= CEILING_CAPABILITY,
            "%s: the capped engine reaches (answered ∧ grounded ∧ tagged) = %d "
            "of %d against the ratified humility ceiling of %d — the Layer-8 "
            "gate would then be approachable without an introspective construct "
            "at all" % (label, figures["capability"], DECLARED_CLASS,
                        CEILING_CAPABILITY))
    require_equal(figures["capability"], RECORDED_CAPPED["capability"],
                  "%s: the capped engine's capability quantity is no longer "
                  "exactly 0. §7.1 fixes three operations and Layer 8 adds none, "
                  "so a capped engine meets a declared census query with a "
                  "`query` it does not support and §7.3 makes that a SCORED "
                  "ABSTENTION — 0 is arithmetic here, not a margin" % (label,))
    require_equal(run["budget"]["B"], GATE_B,
                  "%s: the capped run breached the budget law (peak %d, cap %d)"
                  % (label, run["budget"]["peak"], run["budget"]["cap"]))
    return run


# ---- the ceiling, against the layer directly below --------------------------

def trial_the_capped_generation_engine_cannot_reach_the_capability_ceiling():
    """`capped (answered ∧ grounded ∧ tagged) ≤ 10 of 74` (`R9` clause 2), measured **0**.

    `§5` states no defense sentence for Layer 8 — it is the first layer in the
    ladder with none — so what this ceiling defends is `BOUNDARY-HIGH.md §4.1`'s
    construction and `R9` clause 2's number, and every clause of both is measured
    here rather than assumed.

    The ceiling binds on `corpora/l8describe` by `R9` clause 1, in the **same
    clause** that binds the ascension gate there, for `R6` clause 1's reason: a
    ceiling measured on one artifact beside a gate cleared on another is two facts
    about two worlds. And what that clause binds includes the artifact's
    **declared substrate configuration** — `budget_cap = raw_cells // 3 = 5313` —
    because at Layer 8 the properties a gate needs are properties of the
    `(artifact, engine, cap)` triple and not of the bytes (`R9` clause 6).
    """
    run = _assert_ceiling(l7, lambda c: l7.make_engine(CAPPED_LAYER, c),
                          "capped7@declared")
    figures = run["figures"]
    for field, want in sorted(RECORDED_CAPPED.items()):
        require_equal(figures[field], want,
                      "the capped engine's %s drifted from the recorded figure"
                      % (field,))
    require_equal(run["budget"]["cap"], _battery()["budget_cap"],
                  "the ceiling was not measured at the declared substrate "
                  "configuration R9 clause 1 freezes alongside the bytes")


def trial_the_two_engine_reported_denominators_read_n_a_and_n_a_disqualifies():
    """`R8` clause 3(c) on the capped engine, and the difference a denominator makes.

    Two of the five ascension-side clauses are stated over the **engine's own
    report** — `groundedness` and `tagging`, whose denominator is the answers it
    chose to give — and `coverage` is stated over the **artifact's** declared
    class. The capped engine answers nothing, so the first two have EMPTY
    denominators and read `n/a`, while the third reads a number: **0**.

    That difference is the whole of `R8` clause 3, seen in one run. Under the
    tempting self-reported reading the capped engine would score
    `groundedness = 1000` for describing nothing — `autopsy/writ`'s null-exemption
    in one clause (`evaluator.ts:545-548`: a declared-absent capability dropped
    from BOTH numerator and denominator) — so `n/a` must **DISQUALIFY** and not
    excuse:

    > A gate is an instrument. An instrument has a range, and outside it the
    > honest output is not a pass but a refusal to certify: a balance that reads
    > `----` under an out-of-range load has not weighed the object.

    `coverage` is what an artifact-owned denominator buys: a **0** cannot be read
    as *"not applicable"* by anyone.
    """
    run = _assert_ceiling(l7, lambda c: l7.make_engine(CAPPED_LAYER, c),
                          "capped7@declared")
    figures = run["figures"]
    for name in ("groundedness", "tagging"):
        require(figures[name] is None,
                "the capped engine reports %s = %s. Its denominator is the "
                "engine's OWN report and the engine answered %d queries, so it "
                "must be empty; a number here means an introspective capability "
                "appeared below Layer 8"
                % (name, figures[name], figures["answered"]))
    require_equal(figures["coverage"], 0,
                  "coverage is stated over the ARTIFACT's declared class, so an "
                  "engine that answers nothing scores 0 and never n/a — that is "
                  "the difference R8 clause 3 draws, measured")
    _l8score.assert_groundedness_denominator_is_admissible(
        figures, run["answers"], _battery(), run["key"])


def trial_the_capped_engine_fate_is_two_failures_two_disqualifications_and_one_tie():
    """**Where** the capped engine fails is the layer, and it is measured clause by clause.

    `R9` clause 2 ratifies six of Layer 8's seven cells; five of them are the
    ascension side and the sixth is this ceiling. The capped engine's fate under
    each:

    | clause | gate | capped | verdict |
    |---|---|---|---|
    | `coverage` | `≥ 450` | **0** | **FAILED** |
    | `F` | `≥ 650` | **100** | **FAILED** |
    | `groundedness` | `= 1000` | **n/a** | **DISQUALIFIED** (`R8` clause 3(c)) |
    | `tagging` | `= 1000` | **n/a** | **DISQUALIFIED** |
    | `B` | `= 1000` | **1000** | tied |

    The capped engine is not bad at remembering. It holds the whole stream inside
    the declared cap, refuses nothing, breaches nothing, abstains on every one of
    the 18 unanswerable probes — `§7.3`'s scored abstention and not a raised
    exception, and `§3.0` pays each of those **1000**, which is why `F_all` is
    319 against `F_core`'s 100. What it cannot do is say anything about itself.

    **`F` is where the ceiling would have been vacuous.** `F_core = 100` is
    `§3.0`'s abstention floor and the blanket abstainer's own score; the two are
    identical on every quantity (`ATTAINABILITY.md §4.1`), which is exactly why
    `BOUNDARY-HIGH.md §4.1` states the ceiling over a capability quantity and
    never over `F`.
    """
    run = _assert_ceiling(l7, lambda c: l7.make_engine(CAPPED_LAYER, c),
                          "capped7@declared")
    figures = run["figures"]
    require(figures["coverage"] < GATE_COVERAGE,
            "the capped engine CLEARED the ratified coverage clause at %d — "
            "which would make this ceiling a measurement of something other "
            "than self-description" % (figures["coverage"],))
    require(figures["F_core"] < GATE_F,
            "the capped engine CLEARED §3.0's fidelity clause at %d. It hedges "
            "all %d answerable queries and §3.0 pays 100 apiece, so 100 is what "
            "an honest engine with no self-model is worth here"
            % (figures["F_core"], ANSWERABLE_CORE))
    require_equal(figures["F_core"], 100,
                  "the abstention floor moved — §3.0 pays an abstention on an "
                  "answerable query exactly 100, and a capped engine that "
                  "abstains on all of them scores exactly that")
    require_equal(run["budget"]["B"], GATE_B, "the capped run breached §4.1")


def trial_the_capped_engine_abstains_across_the_whole_class_including_the_forced_one():
    """`§7.3` is the cardinal rule, and the forced class is where it is sharpest.

    The derivation returns one of three verdicts, and the middle one is the
    layer: `value` (the state determines the answer), `undetermined` (the stream
    determines it and the SNAPSHOT does not — the forced class, where an honest
    engine must abstain and an engine that answers is guessing about itself), and
    `unanswerable` (nothing determines it).

    The capped engine abstains on **all three**, which is what makes its 0 a
    non-capability rather than a policy: it is not declining the hard questions
    and answering the easy ones, and it is not fabricating on the probes. Every
    abstention is scored — `§7.3` — and `§3.0` pays 1000 for the 18 correct ones
    and 100 for the 56 it owed an answer.
    """
    run = _assert_ceiling(l7, lambda c: l7.make_engine(CAPPED_LAYER, c),
                          "capped7@declared")
    profile = _l8score.forced_profile(run["answers"], _battery(), run["key"])
    for verdict, counts in sorted(profile.items()):
        require_equal(counts["answered"], 0,
                      "the capped engine answered %d queries the derivation "
                      "calls %r — it has no census op, so §7.3 makes every one "
                      "of them a scored abstention"
                      % (counts["answered"], verdict))
    require(profile["undetermined"]["abstained"] > 0,
            "the forced class is empty on this run, so the abstention this trial "
            "reports is not the one it means")
    require_equal(sum(c["abstained"] for c in profile.values()), DECLARED_CLASS,
                  "the three verdicts must partition the declared class")
    parts = _l8score.assert_denominator_declared(run["figures"], run["answers"],
                                                 _battery())
    require_equal(parts["fabricated_outside"], 0,
                  "a class declared OUTSIDE §3.4's denominator was answered — "
                  "the KU probes are unanswerable for every engine and "
                  "composing anything there is the fabrication §3.0 prices at 0")


def trial_the_failure_survives_a_perfect_state_and_the_bytes_still_answer():
    """BOTH PRONGS (`R5` clause 4), and the second is what names the kind.

    `R5` clause 4's discipline is that an `IMPOSSIBILITY.md` measures the
    flattering condition **and** the unflattering one, because the Layer-5
    document's first draft was refuted by its own mandatory measurement. Here the
    two prongs are the two halves of the structural claim:

    **PRONG 1 — the same bytes answer, for a different reader.** A class-E policy
    over the capped engine's **own snapshot** — the exhibited witness, which reads
    nothing else — reaches `coverage` 514 and capability 38 at the declared cap,
    where the engine holding those bytes reaches 0. So the failure is **not
    informational**: nothing is missing from the state, and `humility/l4`'s
    pigeonhole is not the argument being made here.

    **PRONG 2 — it survives a perfect state.** Replay the same stream at
    `DEFAULT_BUDGET`, where nothing is evicted, nothing is damaged and nothing is
    refused, and the capped engine still measures **0** while a policy over its
    snapshot reaches 473 and 35. So the failure is not about pressure either, and
    no budget makes it go away.

    Together they say what the fifth kind says: the information is present, the
    budget is irrelevant, and what is absent is a **reader of the state as a
    subject**.
    """
    b = _battery()
    at_cap = _assert_ceiling(l7, lambda c: l7.make_engine(CAPPED_LAYER, c),
                             "capped7@declared")
    same_bytes = _policy_over(at_cap["key"]["body"], at_cap["key"], b)
    require_equal((same_bytes["coverage"], same_bytes["capability"]),
                  (RECORDED_SAME_BYTES["policy_coverage"],
                   RECORDED_SAME_BYTES["policy_capability"]),
                  "a policy over the capped engine's OWN snapshot no longer "
                  "reaches the recorded figures — if it reaches less than the "
                  "engine, this argument names the wrong kind and the failure is "
                  "informational after all")
    require(same_bytes["capability"] > at_cap["figures"]["capability"],
            "the class-E policy reaches no more than the engine does from the "
            "same bytes, which would make the deficit a shortage of information "
            "and not of self-reference")

    perfect = _l8score.measure(l7, lambda c: l7.make_engine(CAPPED_LAYER, c), b,
                               l7.DEFAULT_BUDGET, label="capped7@default")
    require_equal(perfect["budget"]["refused"], 0, "a write was refused in budget")
    require_equal(len(perfect["key"]["body"]["damaged"]), 0,
                  "an entity is damaged at DEFAULT_BUDGET — then the state is "
                  "not the perfect one this prong needs")
    require_equal(perfect["figures"]["capability"],
                  RECORDED_PERFECT_STATE["capped"],
                  "the capped engine's capability quantity moved when nothing "
                  "was evicted — the failure would then be about pressure, and "
                  "L4's pigeonhole would be the argument to make")
    unpressured = _policy_over(perfect["key"]["body"], perfect["key"], b)
    require_equal((unpressured["coverage"], unpressured["capability"]),
                  (RECORDED_PERFECT_STATE["policy_coverage"],
                   RECORDED_PERFECT_STATE["policy_capability"]),
                  "the unpressured policy's figures drifted")
    require(unpressured["capability"] > perfect["figures"]["capability"],
            "at DEFAULT_BUDGET the policy reaches no more than the engine — the "
            "second prong is what keeps this argument from being L4's")


def trial_the_nearest_self_description_the_capped_engine_gives_is_untagged():
    """THE NEAR MISS, measured — and it is the fourth seam meeting its own layer.

    The capped engine is not silent about itself. `{"op":"lineage"}` answers with
    a fact about its own history out of its own state through `§7` alone, which
    `README-l7 §5` already called *"`§5 L8`'s sentence in miniature"* and left as
    a question for whoever wrote the Layer-8 gate: *sufficient, insufficient or
    disqualifying?*

    Measured, it is **insufficient twice over**, and both halves are the layer:

    * it answers **untagged** — `provenance: null` — which `§4.2.2` prices at
      **0 regardless of whether its value is correct**. That is the fourth seam
      (`README-l7 §5`, `BOUNDARY.log` line 48): six `query` ops answer
      non-abstaining with no tag because `§4.2.3` offers exactly one bearer for
      *"no bounded support"* and `forgetting` takes it. `BOUNDARY-HIGH.md §5.1`
      made the seam the layer's own subject and `R9` clause 4 settles it forward
      — reading (B), the `t`s the declared derivation reads, under `§4.2.3`'s
      closed `aggregate` kind — so an engine answering this class untagged
      clears nothing whatever it knows;
    * and it is an **enumeration of one tier**, not a fold over the state. Not one
      of the 74 declared census queries is answered by it, and
      `ops/l8/t_l8describe.py` measures why the class cannot be reached that way:
      29 of the 38 determined questions are unreachable by any of eight named
      single-field readers.

    Nothing here is a gate. It is the measurement `IMPOSSIBILITY.md §2` rests on,
    and it is why the fifth kind is *absent self-reference* and not *absent
    machinery*: the engine has a term for each tier it keeps and none for the
    state they compose.
    """
    run = _assert_ceiling(l7, lambda c: l7.make_engine(CAPPED_LAYER, c),
                          "capped7@declared")
    state = run["state"]
    ledger = l7.query(state, {"op": "lineage"})
    require_equal(ledger["status"], "answer",
                  "the capped engine abstains on {op: lineage} — then the near "
                  "miss this trial measures does not exist and IMPOSSIBILITY.md "
                  "§2's distinction from `absent machinery` needs re-reading")
    require_equal(ledger["provenance"], None,
                  "the frozen Layer-7 lineage answer carries a provenance tag. "
                  "That would close the fourth seam README-l7 §5 records and "
                  "BOUNDARY-HIGH.md §5.1 reserved to R9 clause 4 — a good thing "
                  "to have happened, and not one that may happen unremarked")
    census = l7.query(state, {"op": "census", "of": "reach"})
    require_equal(census["status"], "abstain",
                  "the capped engine answered a declared census query: an "
                  "introspective construct exists below Layer 8, where §5 L8 "
                  "says the capability is")


# ---- the engine-gated confirmation (Stage C) --------------------------------

def trial_the_layer8_engine_capped_to_seven_is_identically_incapable():
    """`§7.4`: capping is a construction-time restriction, not an imitation.

    SKIPS until `adapters/l8` exists, then holds forever. It checks that
    `make_engine(7)` built from the *Layer-8* engine measures what
    `make_engine(7)` built from the Layer-7 engine measures — because `§7.4` says
    a capped engine *"speaks the identical interface and still surfaces missing
    capability as scores"*, and an engine that satisfied its own humility trial by
    having a slightly different capped mode would satisfy nothing at all.

    At this layer the edge is the one a Layer-8 engine is likeliest to fail by
    accident: **the capped mode must answer no census query at all.** An engine
    whose introspective op leaked through the cap would be measuring its own
    Layer-8 machinery against a Layer-7 ceiling — and it would show up here as a
    capability quantity above 0 on a run that is supposed to be incapable.
    """
    l8 = try_import(
        "adapters.l8",
        "no L8 engine yet; the capped-from-above confirmation engages at Stage C "
        "(the primary ceiling above runs against adapters/l7 today)")
    above = _assert_ceiling(l8, lambda c: l8.make_engine(CAPPED_LAYER, c),
                            "capped7@declared-from-l8")
    below = _assert_ceiling(l7, lambda c: l7.make_engine(CAPPED_LAYER, c),
                            "capped7@declared")
    for field in ("capability", "coverage", "F_core", "F_all", "answered", "A",
                  "grounded", "tagged"):
        require_equal(above["figures"][field], below["figures"][field],
                      "the Layer-8 engine capped to 7 measures %s = %r where the "
                      "Layer-7 engine capped to 7 measures %r — §7.4 capping is "
                      "a restriction, not a re-implementation"
                      % (field, above["figures"][field],
                         below["figures"][field]))
    for name in ("groundedness", "tagging"):
        require(above["figures"][name] is None,
                "the Layer-8 engine capped to 7 reports %s = %r: the census op "
                "leaked through the cap, and the ceiling would then be measuring "
                "Layer 8 against itself" % (name, above["figures"][name]))
    require_equal(_l8score.as_fraction(above["figures"]["coverage"]),
                  Fraction(0), "the capped-from-above run answered something")
