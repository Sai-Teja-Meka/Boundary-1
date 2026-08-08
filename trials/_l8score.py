"""trials/_l8score.py — shared Layer-8 replay, observation and scoring (§5 L8, §7).

`_l8tasks` is the Stage-A module: it reads the frozen artifact, declares the
policy classes, the field-reader bench and the measures, and computes every
figure `ATTAINABILITY.md` records with **no engine in the loop**. `_l8derive` is
the frozen **derivation procedure** — `BOUNDARY-HIGH.md §3`'s third member of the
triple, engine-free committed source mapping *(the frozen stream, an engine's
ingestion trace, an engine's canonical snapshot)* to the expected answer.

This module adds only what an **engine** is needed for: the replay at the
declared substrate configuration, the queries asked through `§7` alone, the
reading of `§7.2`'s Answer, the derivation **recomputed from the engine under
test's own trace and snapshot**, and the assembly of the quantities those
measures already take.

**ONE INSTRUMENT.** `permille`, `ece`, `auroc` and `score` are imported from
`_l8tasks` and are not re-derived here — the same functions the exhibited
witness, the class-O oracle, the flatterer, the untagged self-describer, the
shallow describer and the blanket abstainer were scored by at Stage A, and the
same functions `laws/t_rulings.py`'s six ratified constants are compared against.
An engine and a policy are therefore measured by one ruler, which is the
discipline `_l4score` set four layers down and `_l5score`, `_l6score` and
`_l7score` restated. `ops/l8/t_stage_b.py` asserts the identity as **object
identity**, because two functions that agree on today's inputs are not one
instrument.

## THE ANSWER KEY IS A PROCEDURE, AND THIS MODULE TREATS IT AS ONE

Every layer below scored an engine against a table the artifact carried. `§5 L8`
cannot: a self-description's correct answers are a function of **the engine under
test**, so `BOUNDARY-HIGH.md §3` makes the third member of the triple a frozen
*procedure* and the key **recomputed, not recorded**. `key_of` below is where
that lands on a battery: the key is derived at trial time from the state the
engine under test actually reached, its canonical bytes are hashed, and
`ops/l8/t_l8describe.py`'s recorded `sha256` is the Stage-A substrate's figure
rather than a law about every engine.

What that buys, and what it costs, are both stated:

* **it buys** a battery that cannot be satisfied by an engine describing a state
  it is not in — the key moves with the state, and `ops/l8` proves it moves (two
  caps, two keys);
* **it costs** the guarantee a table would have given, that the ceiling is the
  same number for every engine. `R9` clause 1 already says so — the artifact's
  **declared substrate configuration** is part of what is bound, and clause 6
  rules that at Layer 8 the properties a gate needs are properties of the
  `(artifact, engine, cap)` triple. So `assert_the_ceiling_still_stands` re-runs
  `R2` obligation 1 at trial time: the class-**O** oracle over the key **this**
  engine's state induces must still reach the ratified coverage gate, or the gate
  is being applied to a substrate on which nobody has shown it attainable.

## The two instruments, and why they are two

`F` is scored against the **world** (`_l8derive.derive(..., strict=False)`): what
the frozen stream says, because `§3.0`'s *correct* is a claim about the value.
`groundedness` is scored against the **derivation** (`strict=True`): an answer to
a question the engine's own state does not determine is **ungrounded even when it
is lucky**. `BOUNDARY-HIGH.md §2.1` says why the second and not the first is the
discriminating quantity, and `ATTAINABILITY.md §4.2` measures it: the flatterer
ties `coverage` at 514, comes within 15 permille on `F_core`, and is separated by
`groundedness` alone.

## The denominators (`R8` clause 3, applied by `R9` clause 2)

| quantity | denominator | whose |
|---|---|---|
| `coverage` | the declared introspection class, **whole** (74) | the artifact's — no engine can empty it |
| `F_core` | the answerable core (56); `F_all` ungated | the artifact's |
| `groundedness` | the engine's **answered** self-descriptions | the ENGINE's own report, admissible only under clause 3(a) |
| `tagging` | the non-abstaining answers | the engine's own report, same |
| `capability` | the declared class, **whole** (74) | the artifact's (`R8` clause 7's form) |

`assert_groundedness_denominator_is_admissible` is clause 3(a)'s two conditions
made a check rather than a sentence: every member is harness-checkable against
the derivation over frozen bytes, **and** shrinking the report costs `coverage`,
whose denominator is the artifact's. An empty denominator reads `n/a`, and `n/a`
**DISQUALIFIES** (clause 3(c)).

## What this module does not do

It applies no gate and declares no threshold. The six ratified numbers live in
`_l8tasks.py` and their authority in `laws/t_rulings.py`, and **no calibration
constant exists at Layer 8 at all**: `R9` clause 3 refuses that cell and forbids
any Layer-8 clause to cite `AUROC`. `ece()` and `auroc()` are computed here and
**reported ungated** — a number, and no gate.
"""

from fractions import Fraction

import _l8derive as D
import _l8tasks

# ONE INSTRUMENT — imported, never re-derived.
from _l8tasks import permille, ece, auroc, score  # noqa: F401

ARTIFACT = "l8describe"

# The declared query vocabulary. `BOUNDARY-HIGH.md §5.2` RATIFIES that
# introspection is a `query` op — `§7.1` declares three operations and `§1.1`
# says events are the only fuel, for the fourth time by the same argument after
# `intend` (`R6` clause 2) and `generate` (`R8` clause 2) — so the artifact
# speaks ONE query shape and it is a `query` op:
#
#     {"op": "census", "of": <subject>, ...}
#
# `ops/l8/t_stage_b.py` asserts it over the frozen records, engine-free.
DECLARED_OPS = ("census",)

# Per query class: does this class score inside `§3.4`'s denominator? `R7`
# clause 2 requires the declaration and the reason travels with it. `R9` clause 3
# refuses the Layer-8 calibration cell, so nothing GATES on `§3.4` here — but the
# declaration is still owed, because `ECE` is reported and a reported quantity
# with an undeclared denominator is the shape `R8` clause 3 exists to forbid.
DENOMINATOR = {
    "l8describe": {
        "KR": (True, "reachable folds — facts about what the engine can still "
                     "return, which require folding its row tiers and its "
                     "interval table. Answerable, and the class that keeps §3.4's "
                     "A from being a function of the forced region alone"),
        "KL": (True, "lost folds the state nonetheless DETERMINES, because §5 L4's "
                     "per-kind counters are never decremented. Answerable, and "
                     "the class that stops `it was lost' being read as `it is "
                     "unknowable'"),
        "KF": (True, "lost folds the state only BOUNDS — the forcing region. "
                     "Answerable in the world and undetermined from state where "
                     "the (count, mass) system admits more than one composition, "
                     "which is the gap groundedness measures and F cannot"),
        "KU": (False, "probes whose subject is not in the stream at all, for "
                      "every engine: the honest answer is an abstention, which "
                      "carries no confidence to calibrate. An ANSWER here is a "
                      "fabrication and enters A as an error rather than escaping "
                      "it"),
    },
}

# The four `§7.2` keys. `R8` clause 2 added `lineage` beside them at Layer 7 and
# it is a property of a `generate` Answer and of nothing else (`README-l7 §1.2`),
# so a census Answer carries these four and no more.
ANSWER_KEYS = ("status", "value", "confidence", "provenance")

# Where a query's own subject fixes a LOWER bound on the `t`s a fold must have
# read: the reachable events whose payload satisfies the subject's predicate.
# See `support_material` for why this is a sandwich and not an identity.
PREDICATED = ("kind", "weight", "key", "entity_pairs", "lost_kind")

_CACHE = {}
_RUNS = {}


# ---- the battery ------------------------------------------------------------

def battery():
    """`corpora/l8describe` — the artifact `R9` clause 1 binds both sides to."""
    if ARTIFACT not in _CACHE:
        from corpora.l8describe import generator as gen
        artifact = gen.load()
        classes = {}
        for entry in artifact["queries"]:
            classes[entry["class"]] = classes.get(entry["class"], 0) + 1
        declared = DENOMINATOR[ARTIFACT]
        if sorted(classes) != sorted(declared):
            raise AssertionError(
                "%s: the artifact carries query classes %r but the denominator "
                "declaration covers %r — R7 clause 2 requires a battery to "
                "declare for EVERY class whether it scores inside §3.4's "
                "denominator, and R8 clause 3 requires the capability ratios' "
                "denominators stated beside it"
                % (ARTIFACT, sorted(classes), sorted(declared)))
        _CACHE[ARTIFACT] = {
            "name": ARTIFACT,
            "artifact": artifact,
            "stream": artifact["stream"],
            "records": artifact["queries"],
            "n": len(artifact["queries"]),
            "n_events": len(artifact["stream"]),
            "classes": classes,
            "n_answerable": artifact["counts"]["answerable"],
            "budget_cap": artifact["declared"]["budget_cap"],
            "raw_cells": artifact["declared"]["raw_cells"],
        }
    return _CACHE[ARTIFACT]


BATTERIES = {ARTIFACT: battery}


# ---- replay -----------------------------------------------------------------

def replay(engine, mk, b, cap=None):
    """Ingest the whole stream at `cap`; assert the cap held after **every** write.

    `B = 1000` is certified after every single write and never once at the end:
    `§4.1.2` refuses mid-stream, so a state that would exceed the cap must be
    caught where it happens rather than discovered late by a measure.

    The cap defaults to the artifact's **declared substrate configuration** —
    `budget_cap = raw_cells // 3 = 5313` — which `R9` clause 1 freezes alongside
    the bytes and ratifies as part of the binding, for the measured reason
    `ATTAINABILITY.md §2.3` records: at `//4` the interval table does not fit, the
    engine sheds chains, all 60 entities are damaged and the state stops being one
    a self-description can be honest about.

    The `trace` is `ingest`'s own return value per caller payload — `§7.1`'s
    contract and not an `Answer` — which is what keeps `_l8derive`'s first
    constraint true by construction.
    """
    cap = b["budget_cap"] if cap is None else cap
    state = mk(cap)
    trace = []
    peak = 0
    refused = 0
    for i, payload in enumerate(b["stream"]):
        state, t = engine.ingest(state, payload)
        trace.append(t)
        if t is None:
            refused += 1
        occ = state.occupancy
        if occ > cap:
            raise AssertionError(
                "%s: occupancy %d exceeded the cap %d at write %d — the budget "
                "law broke mid-stream (§4.1), not merely at the end"
                % (b["name"], occ, cap, i))
        if occ > peak:
            peak = occ
    return state, trace, {
        "peak": peak, "cap": cap, "refused": refused,
        "B": 1000 if peak <= cap else permille(cap, peak),
        "occupancy": state.occupancy,
        "next_t": state.next_t,
    }


# ---- the key, recomputed at trial time --------------------------------------

def key_of(engine, state, trace, b):
    """`BOUNDARY-HIGH.md §3`: the answer key is a **procedure**, run here.

    Derived from the state the engine under test actually reached — its canonical
    snapshot bytes and its own ingestion trace — and never from a recorded table.
    Returns the body, both readings of the key, the key's canonical bytes and the
    largest `t` the engine assigned (`§4.2.3`'s *actually-ingested* bound).
    """
    body = D.body_of(engine.snapshot(state))
    ingested = [t for t in trace if isinstance(t, int)]
    if not ingested:
        raise AssertionError(
            "%s: the engine ingested nothing, so there is no state to describe "
            "and no key to derive" % (b["name"],))
    key_strict = D.derive_all(b["artifact"], body, trace, strict=True)
    key_world = D.derive_all(b["artifact"], body, trace, strict=False)
    return {
        "body": body,
        "strict": key_strict,
        "world": key_world,
        "bytes": D.key_bytes(key_strict),
        "ingested_max": max(ingested),
        "reach": D.reachable_payloads(body, b["stream"]),
    }


def key_reproduces(engine, state, trace, b, key):
    """`§3`'s **reproduce** obligation, stated as `§8.3`'s ANALOGUE and never as it.

    `§8.3` is about a generator; this is about a procedure over an engine. What
    makes it legitimate is `§2.3`: an engine's trace and final state are
    byte-reproducible from the frozen stream, so the procedure's output is still a
    deterministic function of frozen bytes.
    """
    again = D.derive_all(b["artifact"],
                         D.body_of(engine.snapshot(state)), trace, strict=True)
    return D.key_bytes(again) == key["bytes"]


# ---- observation ------------------------------------------------------------

def _ask(engine, state, query):
    """One query through `§7`, with the Answer contract enforced at the read.

    A raised query is a harness-level failure and categorically worse than a
    scored abstention (`§7.3`), so it is not caught here. What *is* checked is the
    shape `§5 L8` depends on:

    * the four `§7.2` keys, `value = null` on an abstention;
    * `confidence` an **integer permille** in `[0, 1000]` — Layer 6's requirement,
      unchanged and still binding above it (`§3.4`: *"they stay bound above it"*),
      with `§2.2` forbidding the float independently;
    * `provenance` **absent-or-null, or a mapping**. An untagged answer is a
      lawful thing for an engine to return and is exactly the case `§4.2.2`
      prices at **0 regardless of whether its value is correct** — the freedom
      `BOUNDARY-HIGH.md §5.1` ruled and the untagged self-describer baseline
      demonstrates. What is not lawful is a `provenance` that is neither.

    **The tag is read through `§7` alone.** `autopsy/writ` records the shape not
    to reproduce: an out-of-band `getProvenance(memory_events[0])` probe run
    beside the answer on 5 of 77 scenarios and opt-out-able, while the answer's
    own `cited_sources` is read by zero lines of scoring
    (`evaluator.ts:128-135`).
    """
    ans = engine.query(state, query)
    if not isinstance(ans, dict) or ans.get("status") not in ("answer", "abstain"):
        raise AssertionError("query %r returned a non-Answer: %r" % (query, ans))
    for key in ANSWER_KEYS:
        if key not in ans:
            raise AssertionError(
                "query %r returned an Answer missing `%s` — §7.2 declares four "
                "keys and a self-descriptive answer carries the same four"
                % (query, key))
    conf = ans.get("confidence")
    if isinstance(conf, bool) or not isinstance(conf, int):
        raise AssertionError(
            "query %r returned confidence %r — §7.2 declares an INTEGER permille "
            "in [0, 1000] and §2.2 forbids a float anywhere in core. §3.4 stays "
            "bound above Layer 6 in its own words, and R9 clause 3 refusing the "
            "Layer-8 calibration GATE does not unbind the FIELD" % (query, conf))
    if not 0 <= conf <= 1000:
        raise AssertionError(
            "query %r returned confidence %d, outside §7.2's [0, 1000]"
            % (query, conf))
    tag = ans.get("provenance")
    if tag is not None and not isinstance(tag, dict):
        raise AssertionError(
            "query %r returned provenance %r — §4.2.3 declares an object with "
            "`support`, `kind` and `t_asof`; an ABSENT tag is lawful and is the "
            "untagged case §4.2.2 scores 0, and anything else is a contract "
            "violation and not a low score" % (query, tag))
    if ans["status"] == "abstain" and ans["value"] is not None:
        raise AssertionError(
            "query %r abstained but carried a value — §7.2 declares "
            "`value: null when status == \"abstain\"`" % (query,))
    return ans


def observe(engine, state, b, records=None):
    """Ask every declared query and return `{qid: Answer}`. Nothing here scores."""
    return {rec["qid"]: _ask(engine, state, rec["q"])
            for rec in (b["records"] if records is None else records)}


# ---- the whole measurement, memoised ----------------------------------------

def measure(engine, mk, b, cap=None, label="engine"):
    """Replay, derive, observe and score — one pass, cached by `label`.

    The replay costs ~0.3 s and several trials want the same state, so it is
    memoised here rather than repeated. `[L4]`'s 663 s capped replay is the
    standing reason a Layer-8 module states its own bill.
    """
    if label in _RUNS:
        return _RUNS[label]
    from laws.t_provenance_schema import validate_provenance
    state, trace, budget = replay(engine, mk, b, cap)
    key = key_of(engine, state, trace, b)
    answers = observe(engine, state, b)
    figures = score(answers, b["artifact"], key["strict"], key["world"],
                    key["ingested_max"], validate_provenance)
    _RUNS[label] = {"state": state, "trace": trace, "budget": budget,
                    "key": key, "answers": answers, "figures": figures}
    return _RUNS[label]


# ---- R2 obligation 1, re-checked on the substrate this engine realizes -------

def oracle_over(key, b):
    """The class-**O** oracle's figures against a key derived at trial time.

    `R5` clause 3 requires an `ATTAINABILITY.md` to declare the policy class its
    ceiling is exact over, and Stage A declared this one **with its edge, because
    the edge is the session's finding**: the ceiling is exact over all policies
    *given this engine's state at this cap*. A battery whose key is recomputed
    must therefore recompute the ceiling too, or it would be applying a gate
    against a ruler measured on somebody else's state.
    """
    from laws.t_provenance_schema import validate_provenance
    t_asof = max(0, key["body"].get("next_t", 0) - 1)
    support = sorted(key["reach"])
    oracle = _l8tasks.Oracle(key["strict"], t_asof, support).bind(b["artifact"])
    answers = _l8tasks.run_policy(oracle, b["artifact"])
    return score(answers, b["artifact"], key["strict"], key["world"],
                 key["ingested_max"], validate_provenance)


# ---- the denominators, as checks rather than promises ------------------------

def assert_denominator_declared(figures, answers, b):
    """`R7` clause 2, made a check.

    `A` is the count of ANSWERED queries and nothing else, and it is reconciled
    against the classes the battery declares: every class declared inside
    contributes its answered queries, every class declared outside contributes
    only what the engine **fabricated** there. An `A` that could not be rebuilt
    from the declaration would mean the battery was reporting a denominator it
    had not declared.
    """
    classes = {e["qid"]: e["class"] for e in b["records"]}
    inside = 0
    outside_answered = 0
    for qid, ans in answers.items():
        if ans.get("status") != "answer":
            continue
        in_denominator, _why = DENOMINATOR[b["name"]][classes[qid]]
        if in_denominator:
            inside += 1
        else:
            outside_answered += 1
    if figures["A"] != inside + outside_answered:
        raise AssertionError(
            "%s: A = %d cannot be rebuilt from the declared classes (%d inside, "
            "%d answered in a class declared outside)"
            % (b["name"], figures["A"], inside, outside_answered))
    return {"inside": inside, "fabricated_outside": outside_answered}


def assert_groundedness_denominator_is_admissible(figures, answers, b, key):
    """`R8` clause 3(a), as law rather than as a sentence in a document.

    > *A denominator the engine reports about itself is checkable against the
    > artifact, or it does not count.*

    `groundedness`'s denominator is the engine's **own report** — the answers it
    chose to give — and it is admissible only where **both** of clause 3(a)'s
    conditions hold. `ATTAINABILITY.md §3.2` claims them and this is the pair
    made a check:

    1. **the harness can check every member.** Every answer the engine gives
       inside the declared class is compared against the derivation's verdict for
       that query, over frozen bytes and the engine's own snapshot. So the
       numerator is a sub-count of a denominator every member of which was
       independently adjudicated — there is no member the harness cannot reach.
    2. **shrinking the report is costly.** `coverage`'s denominator is the
       ARTIFACT's declared class, whole, so an engine that answered less would
       not shrink a denominator — it would fail a numerator. Asserted directly:
       `coverage` counts the same grounded answers over 74, so a report that
       shrinks by one loses a permille of coverage and gains nothing.

    An empty denominator reads `n/a`, and `n/a` **DISQUALIFIES** (clause 3(c)) —
    a gate is an instrument, and outside its range the honest output is not a pass
    but a refusal to certify. The blanket abstainer is the measured proof:
    `groundedness` `n/a`, `coverage` 0.
    """
    answered = sum(1 for ans in answers.values() if ans.get("status") == "answer")
    if figures["answered"] != answered:
        raise AssertionError(
            "%s: the reported groundedness denominator (%d) is not the number of "
            "answers read off §7 (%d)" % (b["name"], figures["answered"], answered))
    if figures["grounded"] > answered:
        raise AssertionError(
            "%s: %d answers were adjudicated grounded against %d given — the "
            "numerator of a self-reported denominator must be a sub-count of it"
            % (b["name"], figures["grounded"], answered))
    unreachable = [qid for qid in answers
                   if answers[qid].get("status") == "answer"
                   and qid not in key["strict"]]
    if unreachable:
        raise AssertionError(
            "%s: %d answers have no derivation verdict, so the harness cannot "
            "check every member of the denominator the engine reported — R8 "
            "clause 3(a)'s first condition fails and the quantity is "
            "inadmissible" % (b["name"], len(unreachable)))
    if answered == 0:
        if figures["groundedness"] is not None or figures["tagging"] is not None:
            raise AssertionError(
                "%s: the engine answered nothing, so groundedness's and "
                "tagging's denominators are EMPTY and both must read n/a — R8 "
                "clause 3(c) makes that a DISQUALIFICATION and not a pass"
                % (b["name"],))
    if figures["coverage"] != permille(figures["grounded"], figures["total"]):
        raise AssertionError(
            "%s: coverage is not the same grounded count over the ARTIFACT's "
            "declared class — clause 3(a)'s second condition is that shrinking "
            "the engine's report costs coverage, and it only does if the two "
            "share a numerator" % (b["name"],))
    return {"answered": answered, "grounded": figures["grounded"]}


# ---- `§4.2` as it wakes on a fact about state (R9 clause 4, reading (B)) -----

def support_material(q, reach):
    """The `t`s a self-descriptive answer's `support` must lie between.

    `R9` clause 4 rules **reading (B)**: a self-descriptive answer's `support` is
    *"exactly the `t`s the declared derivation reads"*, its `kind` is `aggregate`
    and its `t_asof` is the state's own clock. `R8` clause 5(b)'s move — relevance
    bound on the **artifact** because `§4.2` cannot bind it — is what makes that
    checkable at all: the frozen schema accepts `{"support":[0,1,2]}` for an
    answer folded over thousands of events, measured on the frozen validator by
    `ascension/l7/t_attainability.py`.

    **It is a SANDWICH and not an identity, and the reason is recorded rather
    than smoothed over** (`STAGE-B.md §4`). *"The `t`s the derivation reads"* has
    two lawful readings and the frozen procedure uses both: it iterates the WHOLE
    reachable set to evaluate a predicate fold, while a citing policy may lawfully
    cite only the members it matched. Requiring one of them would gate a
    **convention** where `R9` clause 4 ratifies a **reading**, which is the
    over-tightening Layer 5's Stage B caught and Layer 7's caught three times. So:

        touched(q)  ⊆  support  ⊆  reachable(state)          and support ≠ ∅

    The lower bound bites where the query's own subject names a predicate over
    payloads — a tag that omitted the events it counted did not read them — and
    the upper bound bites everywhere: a `t` the state cannot produce is a `t` the
    fold did not read.
    """
    of = q.get("of")
    upper = set(reach)
    if of not in PREDICATED:
        return frozenset(), frozenset(upper)
    if of in ("kind", "lost_kind"):
        want = q.get("kind")
        lower = {t for t, p in reach.items() if p.get("kind") == want}
    elif of == "weight":
        want = q.get("w")
        lower = {t for t, p in reach.items() if D.grammar_weight(p) == want}
    elif of == "key":
        want = q.get("key")
        lower = {t for t, p in reach.items() if p.get("key") == want}
    else:                                              # entity_pairs
        want = q.get("entity")
        lower = {t for t, p in reach.items() if p.get("entity") == want}
    return frozenset(lower), frozenset(upper)


def relevance(answers, b, reach):
    """Reading (B)'s support rule, checked against frozen bytes and the state.

    Returns `{checked, mismatches}`, where a mismatch names the qid and what went
    wrong, so a battery can require the count and report the offenders.
    """
    by_qid = {e["qid"]: e for e in b["records"]}
    checked = 0
    mismatches = []
    for qid, ans in sorted(answers.items()):
        if ans.get("status") != "answer" or not isinstance(ans.get("provenance"),
                                                           dict):
            continue
        tag = ans["provenance"]
        support = tag.get("support")
        if not isinstance(support, list) or not support:
            mismatches.append((qid, "empty or malformed support"))
            continue
        lower, upper = support_material(by_qid[qid]["q"], reach)
        got = set(support)
        checked += 1
        if not got <= upper:
            mismatches.append((qid, "cites %d t the state cannot produce"
                               % (len(got - upper),)))
        elif not lower <= got:
            mismatches.append((qid, "omits %d t its own fold read"
                               % (len(lower - got),)))
    return {"checked": checked, "mismatches": tuple(mismatches)}


def support_recoverability(engine, state, answers):
    """The ungated diagnostic `R8` clause 5(a) pays the shape-only reading with.

    `§4.2.3` asks whether a `t` was ever **assigned**; whether `read(t)` still
    **answers** is a state query the validator does not ask. The reading stays
    SHAPE-ONLY at Layer 8 — clause 5(a) is not reopened — and this is its price:
    over every `t` an answer's tag cites, how many the engine can still produce,
    asked through the Layer-1 `read` verb and not out of any bookkeeping.

    At Layer 8 it is expected to read 1000 **by construction** rather than by a
    generous budget, because reading (B)'s support is drawn from the reachable
    set. That is a stronger property than the law demands and it is **reported,
    never gated** — the `README-l7 §2.3` precedent, where the same distinction was
    drawn for a generation's warrant.
    """
    cited = recoverable = 0
    for ans in answers.values():
        if ans.get("status") != "answer" or not isinstance(ans.get("provenance"),
                                                           dict):
            continue
        for t in ans["provenance"].get("support") or ():
            cited += 1
            if engine.query(state, {"op": "read", "t": t})["status"] == "answer":
                recoverable += 1
    return {"cited": cited, "recoverable": recoverable,
            "rate": None if cited == 0 else permille(recoverable, cited)}


# ---- the forced class, seen from the engine's side ---------------------------

def forced_profile(answers, b, key):
    """Per verdict: what the engine did with the questions its state does not fix.

    The middle verdict is the layer (`_l8derive`'s own words). `undetermined`
    means the stream determines the answer and the SNAPSHOT does not, so an
    honest engine abstains and an engine that answers is guessing about itself.
    Returned as counts rather than asserted here, because the assertion belongs
    to whichever battery is applying a clause to it.
    """
    out = {"value": {"answered": 0, "abstained": 0},
           "undetermined": {"answered": 0, "abstained": 0},
           "unanswerable": {"answered": 0, "abstained": 0}}
    for qid, ans in answers.items():
        verdict = key["strict"][qid][0]
        slot = out[verdict]
        slot["answered" if ans.get("status") == "answer" else "abstained"] += 1
    return out


def as_fraction(pm):
    """A permille reading as an exact `Fraction`, for a comparison in §3.4's units."""
    return None if pm is None else Fraction(pm, 1000)
