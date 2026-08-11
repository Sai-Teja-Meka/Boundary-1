"""laws/ — the ruling supplement and the authority of every gate a trial applies.

`BOUNDARY-RULINGS.md` is the frozen, append-only supplement created by the
`RULING` session, under the mechanism `BOUNDARY.md §5` itself anticipates when it
defers the Layer-8 and Layer-9 thresholds to a document written at the Phase 3→4
gate: **a frozen supplement may bind.** It never amends the constitution; it
settles questions the constitution leaves open — which corpus a stated gate binds
on, which reading of a ratified defense sentence the trials implement, and what
procedure binds future gates.

This is a **laws** trial rather than an ops one because what it guards is
*legality*, not capability (§6): a gate applied without authority is an illegal
gate regardless of what any engine scores against it, and a ledger that stops
being append-only has broken the discipline every layer above it rests on.

Three things are checked.

## 1. The supplement exists and is well-formed

Entry IDs are `R1, R2, …`, contiguous from 1, in order, never reused. Every entry
declares its frozen status and its holding. The header carries the append-only
declaration, because that declaration is what check 2 enforces.

## 2. The append-only ledgers are append-only, against git history

`BOUNDARY.md §9.2` and `CLAUDE.md §5`: old `BOUNDARY.log` lines are never
rewritten, and each `BOUNDARY-RULINGS.md` entry is frozen the moment it is
committed. Both are therefore **strictly append-only files**, and that is a
property git can settle rather than a promise a session makes to itself: every
committed version of each ledger must be a **byte-exact prefix** of the file on
disk now. An edited line, a deleted entry, a re-worded ruling — each breaks the
prefix and goes red.

`BOUNDARY-RULINGS.md` has **no** committed version on the commit that creates it,
so its check is vacuous exactly once. `BOUNDARY.log` is required to have at least
one, which is what keeps the mechanism demonstrably live: the same prefix walk
runs over a file with real history on every run, so a broken walk cannot hide
behind an empty set. This mirrors `t_l3streamb.py`'s use of `l3stream` to prove
its rank statistic is not vacuously satisfied.

Skips only when git itself is unavailable (a source export rather than a clone) —
never when the answer would be inconvenient.

## 3. Every gate a trial applies is authorized

The registry below names **every** gate threshold and humility ceiling any trial
applies, with the authority for each: a literal clause of the `BOUNDARY.md §5`
table, or a `BOUNDARY-RULINGS.md` entry, or both — thresholds come from §5, and a
ruling may bind a threshold to a corpus without touching it (R1). Three things
are then checked together, and the third is what gives the first two teeth:

  * the declared authority text **actually occurs** in the document claimed;
  * the declared value **equals** the constant in the trial source, read by `ast`
    from the file rather than by importing it;
  * **no constant escapes the registry** — every module-level `GATE_*` /
    `CEILING_*` integer anywhere under `trials/` must be declared here. A future
    session cannot introduce an unauthorized gate by writing one down, because
    writing one down is exactly what this check looks for.

The scope is stated honestly: this binds module-level gate constants, which is
the form every gate in the suite takes. A threshold buried as a literal inside a
function body would not be caught, and the remedy for that is the convention this
check enforces — gates are named constants, at module level, or they are not
gates.
"""

import ast
import os
import re
import subprocess

from _harness import PROJECT_ROOT, require, require_equal, skip

TRIALS_DIR = os.path.join(PROJECT_ROOT, "trials")
RULINGS_PATH = os.path.join(PROJECT_ROOT, "BOUNDARY-RULINGS.md")
BOUNDARY_PATH = os.path.join(PROJECT_ROOT, "BOUNDARY.md")

# The two strictly append-only ledgers, and whether history is required to exist.
# BOUNDARY.log must have committed versions: it is what proves the prefix walk is
# live rather than vacuously satisfied on an empty set.
LEDGERS = (("BOUNDARY.log", True), ("BOUNDARY-RULINGS.md", False))

CONST_PREFIXES = ("GATE_", "CEILING_")

ENTRY_HEADING = re.compile(r"^# (R\d+) — (.+)$", re.MULTILINE)


# --- the gate registry ------------------------------------------------------
# (trial file, constant, value, authorities, note). An authority is
# ("BOUNDARY.md", <clause>) or ("BOUNDARY-RULINGS.md", <entry id>); the clause
# must occur verbatim in that document.

def _s5(clause):
    return ("BOUNDARY.md", clause)


def _ruling(entry):
    return ("BOUNDARY-RULINGS.md", entry)


AUTHORIZED_GATES = (
    ("ascension/l1/t_retention.py", "GATE_F", 1000, (_s5("F=1000"),),
     "§5 L1 retention fidelity"),
    ("ascension/l1/t_retention.py", "GATE_C", 995, (_s5("C≥995"),),
     "§5 L1 coverage"),
    ("ascension/l1/t_retention.py", "GATE_B", 1000, (_s5("B=1000"),),
     "§5 L1 budget; §4.1 makes it absolute"),

    ("ascension/l2/t_recall.py", "GATE_CUE_C", 900, (_s5("cue-C≥900"),),
     "§5 L2 cue coverage"),
    ("ascension/l2/t_recall.py", "GATE_F", 950, (_s5("F≥950"),),
     "§5 L2 fidelity"),
    ("ascension/l2/t_recall.py", "GATE_B", 1000, (_s5("B=1000"),),
     "§5 L2 budget"),
    ("humility/l2/t_recall.py", "CEILING_CUE_C", 100,
     (_s5("capped cue-C ≤ 100"),), "§5 L2 humility ceiling"),

    ("ascension/l3/t_forgetting.py", "GATE_WEIGHTED_C", 850,
     (_s5("weighted-C≥850"), _ruling("R1")),
     "threshold from §5 L3, unchanged; R1 binds it to corpora/l3streamb"),
    ("ascension/l3/t_forgetting.py", "GATE_UNWEIGHTED_C", 90,
     (_s5("unweighted-C≥90"), _ruling("R1")),
     "threshold from §5 L3, unchanged; R1 binds it to corpora/l3streamb"),
    ("ascension/l3/t_forgetting.py", "GATE_F", 950,
     (_s5("F≥950"), _ruling("R3")),
     "threshold from §5 L3, unchanged; R3 settles the reading of F under eviction"),
    ("ascension/l3/t_forgetting.py", "GATE_B", 1000, (_s5("B=1000"),),
     "§5 L3 budget; binds on both streams whatever R1 says about coverage"),
    ("humility/l3/t_forgetting.py", "CEILING_WEIGHTED_C", 300,
     (_s5("capped weighted-C ≤ 300"),),
     "§5 L3 humility ceiling; no ruling reaches it"),

    # Layer 4. The ratified §5 L4 thresholds, unchanged, bound to
    # corpora/l4stream by R4 — the same shape as R1's Layer-3 binding: a ruling
    # binds a threshold to a corpus without touching it. R4 also settles the two
    # readings these constants are meaningless without (the footprint's unit, and
    # pricing rule P), which is why GATE_FOOTPRINT cites it and why every one of
    # them does. `t_attainability.py` names them to ask whether a corpus admits
    # them (R2 obligations 1 and 2); the Stage-B battery that applies them to an
    # engine is not written yet.
    ("ascension/l4/t_attainability.py", "GATE_FOOTPRINT", 250,
     (_s5("footprint≤250"), _ruling("R4")),
     "threshold from §5 L4, unchanged; R4 clause 2 reads it in permille of the "
     "raw episodic footprint and clause 3 prices the cells it counts"),
    ("ascension/l4/t_attainability.py", "GATE_RECONSTRUCTION_F", 900,
     (_s5("reconstruction F≥900"), _ruling("R4")),
     "threshold from §5 L4, unchanged; R4 clause 4 keeps it on the literal §3.0 "
     "table — R3 excludes L4 and no extension was taken"),
    ("ascension/l4/t_attainability.py", "GATE_C", 850,
     (_s5("C≥850"), _ruling("R4")),
     "threshold from §5 L4, unchanged; R4 clause 1 binds it to corpora/l4stream"),
    ("ascension/l4/t_attainability.py", "GATE_B", 1000,
     (_s5("B=1000"), _ruling("R4")),
     "§5 L4 budget; under R4 clause 2 the same number as the footprint cap, "
     "certified after every write rather than on the final state"),
    ("ascension/l4/t_attainability.py", "CEILING_RECONSTRUCTION_F", 400,
     (_s5("capped reconstruction F ≤ 400 at footprint≤250"), _ruling("R4")),
     "§5 L4 humility ceiling, unchanged; R4 binds the Layer-4 humility trial to "
     "corpora/l4stream, where the capped arithmetic bound is 325"),

    # Layer 4, Stage B: the same ratified numbers, now applied to an ENGINE
    # rather than asked of a corpus. `t_consolidation.py` (ascension) is
    # engine-gated and skips until Stage C; `humility/l4` measures the capped
    # forget-only engine today. The duplication of a *value* across files is
    # what this registry is for — both copies are bound to one §5 clause and one
    # ruling here, so they cannot drift apart silently.
    ("ascension/l4/t_consolidation.py", "GATE_FOOTPRINT", 250,
     (_s5("footprint≤250"), _ruling("R4")),
     "threshold from §5 L4, unchanged; R4 clause 2 reads it in permille of the "
     "raw episodic footprint and clause 3 prices the cells it counts"),
    ("ascension/l4/t_consolidation.py", "GATE_RECONSTRUCTION_F", 900,
     (_s5("reconstruction F≥900"), _ruling("R4")),
     "threshold from §5 L4, unchanged; R4 clause 4 keeps it on the literal §3.0 "
     "table — the concession was examined and declined"),
    ("ascension/l4/t_consolidation.py", "GATE_C", 850,
     (_s5("C≥850"), _ruling("R4")),
     "threshold from §5 L4, unchanged; R4 clause 1 binds it to corpora/l4stream"),
    ("ascension/l4/t_consolidation.py", "GATE_B", 1000,
     (_s5("B=1000"), _ruling("R4")),
     "§5 L4 budget; under R4 clause 2 the same number as the footprint cap, "
     "certified after every write rather than on the final state"),
    ("humility/l4/t_consolidation.py", "CEILING_RECONSTRUCTION_F", 400,
     (_s5("capped reconstruction F ≤ 400 at footprint≤250"), _ruling("R4")),
     "§5 L4 humility ceiling, unchanged; measured against make_engine(3) at "
     "footprint 250 on corpora/l4stream per R4"),
    ("humility/l4/t_consolidation.py", "GATE_FOOTPRINT", 250,
     (_s5("footprint≤250"), _ruling("R4")),
     "the footprint the §5 L4 ceiling is stated AT — the capped engine is "
     "squeezed to it before the ceiling means anything"),

    # Layer 4, Stage C: the ratified footprint again, in the two files the
    # ENGINE brought with it. Neither applies it as a gate an engine must clear
    # on a corpus R4 binds — `ops/l4` prices a design the engine did not choose
    # against it, and `strain/l4` states the footprint murk's dirt is thrown at,
    # murk having been kept as dirt and retired as a ruler by R4 clause 1. They
    # are registered all the same, because the registry's rule is that a §5
    # number cannot appear in a trial without a recorded authority, whatever the
    # trial does with it.
    ("ops/l4/t_l4_composition.py", "GATE_FOOTPRINT", 250,
     (_s5("footprint≤250"), _ruling("R4")),
     "threshold from §5 L4, unchanged; used to price the two-way indexed schema "
     "the engine could not afford (R4 clause 2's permille reading, clause 3's "
     "pricing rule)"),
    ("strain/l4/t_consolidation_strain.py", "GATE_FOOTPRINT", 250,
     (_s5("footprint≤250"), _ruling("R4")),
     "threshold from §5 L4, unchanged; the footprint the murk strain is stated "
     "at, per R4 clause 1's keeping of murk as dirt rather than as a ruler"),
    ("strain/l4/t_demotion_seam.py", "GATE_FOOTPRINT", 250,
     (_s5("footprint≤250"), _ruling("R4")),
     "threshold from §5 L4, unchanged; the pressure the demotion-seam strains "
     "are stated at rather than a gate they apply — the blocking surface exists "
     "BECAUSE of it (README-l4 §0.1: at 250 permille exactly one access path is "
     "affordable), so the number is the strain's premise"),

    # The inheritance class (trials/inheritance/README.md). It introduces no
    # threshold of its own: every gate it applies is a ratified §5 clause of a
    # layer BELOW the one being ascended to, re-applied to the current engine at
    # cap N on an in-budget substrate. Where an inherited claim is exactness
    # rather than a threshold (nothing is under pressure, so everything must be
    # recalled), it is asserted as an identity and is deliberately not a gate.
    ("inheritance/l4/t_inheritance.py", "GATE_L2_CUE_C", 900,
     (_s5("cue-C≥900"),),
     "§5 L2 cue coverage, re-applied at layer_cap = 4"),
    ("inheritance/l4/t_inheritance.py", "GATE_L2_F", 950, (_s5("F≥950"),),
     "§5 L2 fidelity, re-applied at layer_cap = 4"),
    ("inheritance/l4/t_inheritance.py", "GATE_B", 1000, (_s5("B=1000"),),
     "the budget law, absolute at every layer (§4.1); asserted in budget, where "
     "a breach cannot be a pressure consequence"),

    # Layer 5, Stage A. The ratified §5 L5 constants, named by the attainability
    # trial ONLY so it can ask whether corpora/l5stream admits them (R2
    # obligations 1 and 2). No engine is measured against any of them — none
    # exists.
    #
    # Six of the seven carry **R5** beside their §5 L5 clause — GATE_F alone
    # carries none of it, being the clause R5 expressly EXCLUDES because it
    # discharges R2 obligation 1 the ordinary way. What that ruling authorizes is
    # stated precisely: R5 settles HOW R2's two obligations are discharged for
    # these constants — by an exhibited ATTAINMENT for a clause the constitution
    # states as an identity (clause 1), and direction-aware and over the
    # CONJUNCTION for a minimizing one (clause 2). It did **not** bind the
    # Layer-5 gate to a corpus.
    #
    # **R6 is what binds the substrate**, and every one of the seven carries it:
    # clause 1 binds the Layer-5 ascension gate AND the humility ceiling to
    # corpora/l5stream (together, because a ceiling measured on one corpus beside
    # a gate cleared on another discriminates nothing), and clause 4 rules the cap
    # the budget law binds at — `budget_cap = raw_cells // 4 = 45 638`. GATE_F
    # therefore carries R6 and not R5: the substrate is ruled for it like every
    # other clause, only the READING of R2 is not.
    #
    # Four of them are the first IDENTITIES in the registry that are not the
    # budget law: for them the oracle ceiling IS the gate, so R2's "strictly
    # below" is undischargeable by the method that discharged Layers 3 and 4.
    # That collision is the Stage-A finding recorded in
    # trials/ascension/l5/ATTAINABILITY.md §5, and R5 is what resolves it.
    ("ascension/l5/t_attainability.py", "GATE_TRIGGER_PRECISION", 1000,
     (_s5("trigger-precision=1000"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; an identity — R5 clause 1 discharges R2 obligation 1 by "
     "the witness ATTAINING it that ATTAINABILITY.md exhibits, rather than by a "
     "gate lying strictly below a ceiling; R6 clause 1 binds it to "
     "corpora/l5stream, where that witness was exhibited"),
    ("ascension/l5/t_attainability.py", "GATE_TRIGGER_RECALL", 1000,
     (_s5("trigger-recall=1000"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; an identity, discharged by exhibited attainment per R5 "
     "clause 1; bound to corpora/l5stream by R6 clause 1"),
    ("ascension/l5/t_attainability.py", "GATE_DUP_FIRE", 0,
     (_s5("dup-fire=0"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; a MINIMIZING clause — R2's 'strictly above' is written "
     "for measures where higher is better and three named baselines tie it, so "
     "R5 clause 2 reads it direction-aware and over the conjunction; R6 clause 1 "
     "binds it to corpora/l5stream"),
    ("ascension/l5/t_attainability.py", "GATE_MISS", 0,
     (_s5("miss=0"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; a MINIMIZING clause, tied by two named baselines; R5 "
     "clause 2, and R6 clause 1 for the corpus"),
    ("ascension/l5/t_attainability.py", "GATE_F", 980,
     (_s5("F≥980"), _ruling("R6")),
     "§5 L5, unchanged; the ONE clause of §5 L5 that discharges R2 obligation 1 "
     "by the ordinary method (980 < the exhibited oracle's 1000), and expressly "
     "EXCLUDED from R5 clause 1 for that reason — which is why it alone among "
     "the Layer-5 constants carries no R5. It carries R6 like every other: "
     "clause 1 binds the whole gate, this clause included, to corpora/l5stream. "
     "R3 does not reach Layer 5 and no extension is requested"),
    ("ascension/l5/t_attainability.py", "GATE_B", 1000,
     (_s5("B=1000"), _ruling("R5"), _ruling("R6")),
     "§5 L5 budget; the identity that has been in this registry since Layer 1 "
     "without ever being scored against an oracle — §3.3 makes any value below "
     "1000 disqualifying, so its ceiling is exactly 1000. R5 REGULARIZES that "
     "practice rather than correcting it: nothing earlier stated was false, and "
     "from here the clause is discharged by attainment. R6 clause 4 rules the "
     "cap it is certified against: budget_cap = raw_cells // 4 = 45 638"),
    ("ascension/l5/t_attainability.py", "CEILING_TRIGGER_RECALL", 50,
     (_s5("capped trigger-recall ≤ 50"), _ruling("R5"), _ruling("R6")),
     "§5 L5 humility ceiling, unchanged; measured 0 on the capped-4 policy, and "
     "structurally so — README-l4 §4 predicts 0 and not near 0, there being no "
     "pending set for a numerator to be drawn from. R5 clause 2 is the reading "
     "under which a baseline tying a minimizing clause does not void it; R6 "
     "clause 1 binds the ceiling to corpora/l5stream in the SAME clause as the "
     "gate, because a ceiling measured on one corpus beside a gate cleared on "
     "another discriminates nothing"),

    # Layer 5, Stage B: the same ratified numbers, now applied to an ENGINE
    # rather than asked of a corpus. `t_prospection.py` (ascension) is
    # engine-gated and skips until Stage C; `humility/l5` measures the capped
    # consolidation engine today. The duplication of a *value* across files is
    # what this registry is for — both copies are bound to one §5 clause and, for
    # the five R5 reaches, to one ruling here, so they cannot drift apart.
    #
    # THE CORPUS IS NOW BOUND, and by R6 rather than by R5. R5 settled a reading
    # and expressly declined the binding; R6 clause 1 takes it, for the ascension
    # gate and the humility ceiling TOGETHER, and R6 clause 4 rules the cap these
    # batteries replay at (raw_cells // 4 = 45 638). So each entry below carries
    # two rulings and they authorize different things: R5 the reading of R2's
    # obligations, R6 the substrate — except GATE_F, which carries R6 alone,
    # being the clause R5 expressly excludes.
    ("ascension/l5/t_prospection.py", "GATE_TRIGGER_PRECISION", 1000,
     (_s5("trigger-precision=1000"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; an IDENTITY, asserted with require_equal rather than a "
     "threshold — R5 clause 1 is why there is no inequality here to widen; R6 "
     "clause 1 binds it to corpora/l5stream"),
    ("ascension/l5/t_prospection.py", "GATE_TRIGGER_RECALL", 1000,
     (_s5("trigger-recall=1000"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; an identity, per R5 clause 1; bound to corpora/l5stream "
     "by R6 clause 1"),
    ("ascension/l5/t_prospection.py", "GATE_DUP_FIRE", 0,
     (_s5("dup-fire=0"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; a MINIMIZING clause read direction-aware and over the "
     "conjunction per R5 clause 2, bound to corpora/l5stream by R6 clause 1. The "
     "Stage-B battery observes it through the query interface and audits it "
     "against the engine's own logical clock — which is R6 clause 2's `t` "
     "semantics doing the auditing, so it is not a number an engine reports "
     "about itself"),
    ("ascension/l5/t_prospection.py", "GATE_MISS", 0,
     (_s5("miss=0"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; a MINIMIZING clause, R5 clause 2; R6 clause 1 for the "
     "corpus, and R6 clause 2 records the one consequence it fixes — a firing is "
     "NOT discretionary, since miss = 0 means an intention whose condition is "
     "satisfied fires"),
    ("ascension/l5/t_prospection.py", "GATE_F", 980,
     (_s5("F≥980"), _ruling("R6")),
     "§5 L5, unchanged; the ONE clause of §5 L5 that is a threshold, expressly "
     "EXCLUDED from R5 clause 1, which is why it alone carries no R5. It carries "
     "R6 clause 1 like every other clause of the gate — the substrate is ruled "
     "for it too. R3 does not reach Layer 5 and no extension is requested"),
    ("ascension/l5/t_prospection.py", "GATE_B", 1000,
     (_s5("B=1000"), _ruling("R5"), _ruling("R6")),
     "§5 L5 budget; asserted after EVERY write, never once at the end, because "
     "§4.1.2 refuses mid-stream. R6 clause 4 rules the cap — raw_cells // 4 = "
     "45 638 — and rules with it that the events the engine emits when triggers "
     "fire compete for cells inside that cap without enlarging it"),
    ("humility/l5/t_prospection.py", "CEILING_TRIGGER_RECALL", 50,
     (_s5("capped trigger-recall ≤ 50"), _ruling("R5"), _ruling("R6")),
     "§5 L5 humility ceiling, unchanged; measured 0 against make_engine(4) — the "
     "frozen Layer-4 engine, run over the whole stream through the generic "
     "interface, which is the half Stage A's policy-side measurement could not "
     "reach. R6 clause 1 binds this ceiling to corpora/l5stream in the SAME "
     "clause as the gate, and carries the measurement in BOTH conditions R5 "
     "clause 4 demands — 945 of 945 intentions held in budget, 30 of 945 at the "
     "ratified cap, trigger-recall 0 either way. IMPOSSIBILITY.md carries the "
     "structural argument"),

    # The inheritance class at Layer 5. As at Layer 4 it introduces no threshold
    # of its own: these are ratified §5 clauses of LOWER layers, re-applied to the
    # current engine at cap 5 on in-budget substrates. The Layer-4 row it adds is
    # asserted as an IDENTITY (C = 1000, reconstruction F = 1000) and therefore
    # declares no constant — a gate constant is what this registry governs, and
    # an in-budget identity is deliberately not one.
    ("inheritance/l5/t_inheritance.py", "GATE_L2_CUE_C", 900,
     (_s5("cue-C≥900"),),
     "§5 L2 cue coverage, re-applied at layer_cap = 5"),
    ("inheritance/l5/t_inheritance.py", "GATE_L2_F", 950, (_s5("F≥950"),),
     "§5 L2 fidelity, re-applied at layer_cap = 5"),
    ("inheritance/l5/t_inheritance.py", "GATE_B", 1000, (_s5("B=1000"),),
     "the budget law, absolute at every layer (§4.1); asserted in budget, where "
     "a breach cannot be a pressure consequence"),

    # Layer 5, Stage C: the strain class. A strain does not apply a gate — it
    # states the pressure a property is asserted UNDER — but this registry's rule
    # is that a §5 number cannot appear in a trial without a recorded authority
    # whatever the trial does with it, which is why `strain/l4`'s copies of
    # GATE_FOOTPRINT are here too.
    ("strain/l5/t_prospection_strain.py", "GATE_DUP_FIRE", 0,
     (_s5("dup-fire=0"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; the clause the fired-ledger strain exists for. It is not "
     "applied as a gate here — `ascension/l5` does that on the binding corpus — "
     "but as the number a ledger-blind reference policy is shown to miss by 199 "
     "on a fixture, which is what makes the guard load-bearing rather than "
     "assumed"),
    ("strain/l5/t_prospection_strain.py", "GATE_MISS", 0,
     (_s5("miss=0"), _ruling("R5"), _ruling("R6")),
     "§5 L5, unchanged; the clause behind the engine's design decision the "
     "absent-mindedness strain measures — the pending set and the fired ledger "
     "are outside every eviction phase, because an engine that could evict "
     "either could be made to break a ratified gate by being poor. R6 clause 2 "
     "left that question to Stage C expressly"),

    # Layer 6, Stage A — ROUND 1, AND NOW THE DEMOTED DIAGNOSTIC. The ratified §5
    # L6 numbers, declared so the attainability arithmetic can be stated in the
    # constitution's own figures — and carrying a §5 clause and NO COMPANION
    # RULING. When they were written that recorded "no gate binds anywhere"; since
    # R7 it records something sharper and permanent, which is why the six entries
    # below are unchanged rather than updated: **R7 clause 1 DEMOTED
    # corpora/l6battery to an ungated diagnostic**, so the same §5 L6 clause is
    # now authorized on one artifact (battery-b, below) and diagnostic on this
    # one, and the registry says so in its own structure by the ABSENCE of a
    # ruling here. DEMOTED_DIAGNOSTICS below makes that absence machine-checked:
    # giving these rows a ruling back — re-promoting the artifact by editing the
    # registry — is RED.
    #
    # The demotion's cause is round 1's own §6, recorded verbatim in R7: n_neg > 0
    # held here FOR THE DECLARED READING and not against an arbitrary reader,
    # because §8.7 injects every murk defect by visible construction and a
    # stream-only rule recovers each family exactly. Nothing is retired: the
    # arithmetic below still runs, still asserts every recorded figure on
    # corpora/l6battery, and is still green.
    #
    # R5 IS ALREADY IN FORCE ON THESE CLAUSES AND IS DELIBERATELY NOT CITED HERE.
    # Clause 2 is forward-binding in its own words *"because Layer 6 needs it
    # immediately (Brier<=40 and ECE<=30 are both minimizing)"*, and clause 1
    # already carries B=1000 as an identity — so R5 governs how these constants
    # are READ without any entry of its own, and the Stage-A arithmetic discharges
    # R2 obligation 2 over the conjunction under it.
    ("ascension/l6/t_attainability.py", "GATE_BRIER", 40,
     (_s5("Brier≤40"),),
     "§5 L6 calibration, unchanged; a MINIMIZING clause with ceiling 0, read "
     "direction-aware under R5 clause 2 — which is cited in ATTAINABILITY.md and "
     "not here, because R5 authorizes a reading and this entry records that no "
     "ruling authorizes a substrate. It is the clause the battery's size was "
     "chosen to make load-bearing: both named constants fail it (45 and 43)"),
    ("ascension/l6/t_attainability.py", "GATE_ECE", 30,
     (_s5("ECE≤30"),),
     "§5 L6 calibration, unchanged; MINIMIZING, ceiling 0. Measured to "
     "discriminate against NOTHING — a base-rate constant confidence puts every "
     "answer in one bin whose mean confidence is its own accuracy, so it scores "
     "0 with no model at all. Recorded rather than repaired: R5 clause 2's "
     "conjunction reading is what carries the obligation past it"),
    ("ascension/l6/t_attainability.py", "GATE_AUROC", 900,
     (_s5("AUROC≥900"),),
     "§5 L6 calibration, unchanged; the only clause both named constants fail by "
     "arithmetic rather than by margin (a constant ranks nothing, every pair "
     "ties, ties count half, AUROC = 1/2 exactly). It is also the clause §3.4 "
     "leaves UNDEFINED at n_neg = 0, which is the whole of the Layer-6 collision "
     "and RULING-R7-DRAFT.md clause 3's question"),
    ("ascension/l6/t_attainability.py", "GATE_F", 950,
     (_s5("abstention-aware F≥950"),),
     "§5 L6 fidelity, unchanged, under the LITERAL §3.0 table — R3 does not reach "
     "Layer 6 in its own text and no extension is requested, the exhibited "
     "witness clearing it at 955. It is what forbids abstaining out of the "
     "commitment class: 1000w + 900a <= 50 is a 50-permille budget spent at 900 "
     "per hedge, and the key-blind abstainer measures 829"),
    ("ascension/l6/t_attainability.py", "GATE_B", 1000,
     (_s5("B=1000"),),
     "§5 L6 budget; the identity in this registry since Layer 1, carried by R5 "
     "clause 1's regularization without needing an entry here. Attained rather "
     "than approached: the battery is scored in budget at DEFAULT_BUDGET with "
     "refused = 0, and §5 L6 states no footprint clause at all"),
    ("ascension/l6/t_attainability.py", "CEILING_AUROC", 600,
     (_s5("capped AUROC ≤ 600"),),
     "§5 L6 humility ceiling, unchanged and NOT APPLIED — trials/humility/l6/ "
     "does not exist and R2's standing order puts the trials after the "
     "arithmetic. It is declared because the attainability arithmetic measures "
     "the capped engine against it: make_engine(5) emits {0, 1000} through §7.2 "
     "itself and scores AUROC 500, so the ceiling is neither breached nor "
     "vacuous — README-l5 §4's stated seam, closed by the battery's commitment "
     "class"),

    # Layer 6, Stage A ROUND 2 — THE BINDING ARTIFACT. The SAME six ratified
    # numbers, declared a second time by the round-2 arithmetic on
    # corpora/l6batteryb, and now carrying **R7** beside their §5 L6 clause.
    #
    # R7 clause 1 binds BOTH sides of the Layer-6 gate — ascension and humility
    # together, for R6 clause 1's reason — to corpora/l6batteryb, and in the same
    # clause demotes corpora/l6battery. So two copies of one §5 clause sit in this
    # registry with different authorities, which is exactly what it is for: the
    # value check keeps them from drifting apart, and the ruling column records
    # which artifact each is authorized on.
    #
    # WHAT R7 AUTHORIZES IS THE SUBSTRATE AND THE n/a LAW, NOT THE READING, and
    # the two are kept distinct here as the R6 session kept R5 and R6. R5 governs
    # how R2's obligations are discharged at this layer without an entry of its
    # own — clause 2 forward-binding in its own words *"because Layer 6 needs it
    # immediately"*, clause 1 carrying B=1000 as the identity it has been since
    # Layer 1, clause 3 the declared policy class, clause 4 the pricing. R7 adds
    # the artifact, the calibration denominator, AUROC's domain, and the two
    # readings (exact-not-permille; the ECE bin index).
    ("ascension/l6/t_attainability_b.py", "GATE_BRIER", 40,
     (_s5("Brier≤40"), _ruling("R7")),
     "§5 L6 calibration, unchanged; MINIMIZING, read direction-aware under R5 "
     "clause 2. On battery-b it is the clause the band's UPPER end keeps "
     "load-bearing — both named constants fail it (45 and 43) and the honest "
     "committer clears it at 23 by pricing the forcing region at the tie's own "
     "confidence of 500. R7 clause 1 binds it to corpora/l6batteryb, and clause "
     "4 rules the bound EXACT (40/1000) rather than permille"),
    ("ascension/l6/t_attainability_b.py", "GATE_ECE", 30,
     (_s5("ECE≤30"), _ruling("R7")),
     "§5 L6 calibration, unchanged; MINIMIZING. Still discriminates against "
     "NOTHING, but round 1's ORDERING IS REVERSED and the reversal is recorded: "
     "the witness's bins agree with themselves exactly (bin 5 at 500 against an "
     "accuracy of one half, which is the tie's own arithmetic) so it attains 0 "
     "and the base-rate constant no longer beats a real model. R7 clause 1 binds "
     "it to corpora/l6batteryb; clause 5 rules the BIN INDEX the witness's "
     "ECE = 0 depends on — bin(conf) = 9 if conf == 1000 else conf // 100"),
    ("ascension/l6/t_attainability_b.py", "GATE_AUROC", 900,
     (_s5("AUROC≥900"), _ruling("R7")),
     "§5 L6 calibration, unchanged; the clause §3.4 leaves UNDEFINED at "
     "n_neg = 0. R7 clause 3 rules that domain: n/a DISQUALIFIES rather than "
     "excuses (a gate is an instrument and declines to certify what it cannot "
     "measure), and a gate citing AUROC binds only where both classes non-empty "
     "is a THEOREM — which battery-b's forcing region supplies, the coin being "
     "withheld and the stream byte-identical under its complement, so n_neg = "
     "100 for every committing reader definable from the stream. R7 clause 1 "
     "binds it to that artifact"),
    ("ascension/l6/t_attainability_b.py", "GATE_F", 950,
     (_s5("abstention-aware F≥950"), _ruling("R7")),
     "§5 L6 fidelity, unchanged, under the LITERAL §3.0 table — R3 does not "
     "reach Layer 6 and R7 requests no extension. On battery-b it is the clause "
     "that KILLS the detect-and-abstain hedger outright at 918, under BOTH "
     "readings of `n/a`: hedging the region costs 90 permille out of a "
     "50-permille budget, so no policy clearing F can reach n_neg = 0 (floor 87). "
     "R7 clause 1 binds it; clause 3(c) records the window that keeps a future "
     "artifact's region large enough for this clause to price hedging out"),
    ("ascension/l6/t_attainability_b.py", "GATE_B", 1000,
     (_s5("B=1000"), _ruling("R7")),
     "§5 L6 budget; the identity in this registry since Layer 1, carried by R5 "
     "clause 1's regularization. Attained rather than approached: battery-b is "
     "scored in budget at DEFAULT_BUDGET with refused = 0, and §5 L6 states no "
     "footprint clause at all — which R7 states again in its own text, creating "
     "none. R7 clause 1 binds the whole gate, this clause included"),
    ("ascension/l6/t_attainability_b.py", "CEILING_AUROC", 600,
     (_s5("capped AUROC ≤ 600"), _ruling("R7")),
     "§5 L6 humility ceiling, unchanged and NOT APPLIED HERE — "
     "trials/humility/l6/ does not exist and R2's standing order puts the trials "
     "after the arithmetic. R7 clause 1 binds this ceiling to "
     "corpora/l6batteryb in the SAME clause as the gate, because a ceiling "
     "measured on one artifact beside a gate cleared on another is two facts "
     "about two worlds: make_engine(5) emits {0, 1000} through §7.2 itself and "
     "scores AUROC 500 there, neither breached nor vacuous, bought by a query "
     "class the engine cannot get right FOR ANY READING"),

    # Layer 6, STAGE B — the batteries, written against an engine that does not
    # exist (R2's standing step: arithmetic -> trials -> engine). The SAME five
    # gate constants a third time, now applied to an ENGINE rather than computed
    # over policies, and carrying the SAME §5 L6 clause and the SAME ruling as
    # the round-2 arithmetic they were derived from — which is the point of
    # registering them: the value check is what keeps the battery's copy and
    # Stage A's copy from drifting apart, on an artifact where the gate's own
    # window arithmetic (R7 clause 3(c)) depends on both being the same number.
    #
    # Every trial that applies one of these is an ENGINE-GATED SKIP this session.
    # A gate constant is registered for what it says, not for whether it ran.
    ("ascension/l6/t_meta_memory.py", "GATE_BRIER", 40,
     (_s5("Brier≤40"), _ruling("R7")),
     "§5 L6 calibration, unchanged; MINIMIZING, read direction-aware under R5 "
     "clause 2 and EXACT under R7 clause 4. Applied to an engine on "
     "corpora/l6batteryb, the artifact R7 clause 1 binds"),
    ("ascension/l6/t_meta_memory.py", "GATE_ECE", 30,
     (_s5("ECE≤30"), _ruling("R7")),
     "§5 L6 calibration, unchanged; MINIMIZING. R7 clause 5's bin index — "
     "bin(conf) = 9 if conf == 1000 else conf // 100 — is the reading this "
     "clause is computed under, asserted engine-free in ops/l6/t_stage_b.py"),
    ("ascension/l6/t_meta_memory.py", "GATE_AUROC", 900,
     (_s5("AUROC≥900"), _ruling("R7")),
     "§5 L6 calibration, unchanged; and the clause R7 clause 3(a) rules the "
     "domain of. The battery states it AS LAW: an engine whose battery-b scores "
     "yield n_neg = 0 FAILS this clause rather than being excused by §3.4's "
     "n/a, on the instrument-range ground the entry gives and against the "
     "null-exemption defect autopsy/writ convicted WRIT of. R7 clause 3(b)'s "
     "forcing region is what makes the domain a theorem here"),
    ("ascension/l6/t_meta_memory.py", "GATE_F", 950,
     (_s5("abstention-aware F≥950"), _ruling("R7")),
     "§5 L6 fidelity, unchanged, under the LITERAL §3.0 table — R3 does not "
     "reach Layer 6 and no extension is requested. Scored over the ANSWERABLE "
     "CORE, the denominator R7 clause 3(c)'s window arithmetic is stated in and "
     "the stricter of the two; F over the whole query set is computed and "
     "reported as the ungated diagnostic"),
    ("ascension/l6/t_meta_memory.py", "GATE_B", 1000,
     (_s5("B=1000"), _ruling("R7")),
     "§5 L6 budget; the identity in this registry since Layer 1, carried by R5 "
     "clause 1. Asserted after EVERY write because §4.1.2 refuses mid-stream, "
     "and on the demoted diagnostic too — the budget law is absolute at every "
     "layer and on every corpus, gated or not"),

    # Layer 6, Stage B — the humility side, GREEN this session against
    # adapters/l5. R7 clause 1 binds this ceiling to corpora/l6batteryb in the
    # SAME clause as the gate, for R6 clause 1's reason.
    ("humility/l6/t_meta_memory.py", "CEILING_AUROC", 600,
     (_s5("capped AUROC ≤ 600"), _ruling("R7")),
     "§5 L6 humility ceiling, unchanged and now APPLIED — the clause round 1 and "
     "round 2 both declared without applying, R2's standing order having put the "
     "trials after the arithmetic. make_engine(5) emits {0, 1000} through §7.2 "
     "ITSELF and measures AUROC 500: neither breached nor vacuous, sat at from "
     "below by arithmetic because a constant ranks nothing"),
    ("humility/l6/t_meta_memory.py", "GATE_AUROC", 900,
     (_s5("AUROC≥900"), _ruling("R7")),
     "§5 L6, unchanged; declared here as the gate the ceiling must sit STRICTLY "
     "BELOW, without which a ceiling is loose rather than load-bearing. It is "
     "not applied to the capped engine as a gate — the ceiling is"),

    # Layer 6, Stage B — the inheritance class at cap 6. Older layers' gates
    # only; the class introduces no measure and no threshold of its own.
    ("inheritance/l6/t_inheritance.py", "GATE_L2_CUE_C", 900,
     (_s5("cue-C≥900"),),
     "§5 L2 cue coverage, re-applied at layer_cap = 6"),
    ("inheritance/l6/t_inheritance.py", "GATE_L2_F", 950, (_s5("F≥950"),),
     "§5 L2 fidelity, re-applied at layer_cap = 6"),
    ("inheritance/l6/t_inheritance.py", "GATE_B", 1000, (_s5("B=1000"),),
     "the budget law, absolute at every layer (§4.1); asserted in budget, where "
     "a breach cannot be a pressure consequence. The Layer-5 row it now carries "
     "declares no constant of its own: §5 L5's clauses are identities in budget, "
     "and an in-budget identity is not a gate this registry governs"),

    # Layer 7, Stage A — AND NOW THE BINDING. The ratified §5 L7 numbers,
    # declared so the attainability arithmetic can be stated in the
    # constitution's own figures. Until R8 they carried a §5 clause and NO
    # COMPANION RULING, which is what "no gate binds on anything" looked like in
    # this registry — the shape BOUNDARY.log line 28 left behind at Layer 5 and
    # line 36 at Layer 6. **R8 clause 1 binds BOTH sides of the Layer-7 gate —
    # ascension and humility together, for R6 clause 1's reason — to
    # corpora/l7compose**, so every one of the eight now carries it.
    #
    # THE CONSTANTS LIVE IN THE SHARED TASK MODULE, quoted once, because the
    # Stage-A arithmetic and the drift trial must apply the same figures and this
    # registry's completeness check reaches `_`-prefixed modules as well as trial
    # files — so quoting them anywhere under trials/ is what makes them
    # discoverable, and there is no cheaper place to hide one.
    #
    # THE SAME CLAUSE ALSO REFUSED THE WHOLE EXISTING STOCK — the FIFTH SUBSTRATE
    # KILL, measured at 85 954 answerable queries with not one answer absent from
    # its own stream. It is a REFUSAL TO BIND and not a demotion, so nothing is
    # named in DEMOTED_DIAGNOSTICS below and no artifact loses an authority it
    # had; what records it here instead is REFUSED_STOCK and the converse check,
    # so that a registry edit binding one of those artifacts is red.
    #
    # THREE AUTHORITIES, KEPT DISTINCT, as the R6 session kept R5 and R6 and the
    # R7 session kept R5 and R7. **R5** governs how R2's obligations are
    # discharged here without an entry of its own — clause 1 the five identities
    # (discharged by exhibited attainment), clause 2 the two minimizing clauses
    # and the conjunction reading, clause 3 the declared policy class, clause 4
    # the pricing — and is deliberately NOT cited on any row. **R7** governs the
    # `n/a` law's ground, clause 4's exact-not-permille reading and clause 5's
    # ECE bin index, and is cited only where a Layer-7 clause applies one of
    # them. **R8** governs the SUBSTRATE, the three denominators §5 does not
    # state, and the reading of §4.2.
    ("_l7tasks.py", "GATE_VALIDITY", 1000,
     (_s5("validity=1000"), _ruling("R8")),
     "§5 L7 generation validity, unchanged; an identity discharged by an "
     "exhibited attainment under R5 clause 1. Its denominator is one §5 does not "
     "state: R8 clause 3(b) binds it to the items the engine TAGS generated, "
     "every member checked by the harness against the declared grammar and the "
     "set unshrinkable without failing tagging — and clause 3(c) makes an empty "
     "one n/a, which DISQUALIFIES, which is why a retrieval-only policy does not "
     "tie this clause at 1000. R8 clause 1 binds it to corpora/l7compose"),
    ("_l7tasks.py", "GATE_NOVELTY", 1000,
     (_s5("novelty=1000"), _ruling("R8")),
     "§5 L7, unchanged; the clause R2 obligation 2 rests on — a retrieval-only "
     "policy misses it by the maximum possible margin, and it is the clause a "
     "self-reported denominator could let evaporate. R8 clause 3(b) binds the "
     "denominator to the items the engine tags generated, checked by the HARNESS "
     "over frozen bytes; clause 1 binds it to corpora/l7compose, where Theorem 2 "
     "makes 'provably never-stored' a property of the ARTIFACT — the composed "
     "item's canonical bytes appear nowhere in all 12 000 payloads"),
    ("_l7tasks.py", "GATE_TAGGING", 1000,
     (_s5("tagging=1000"), _ruling("R8")),
     "§5 L7, unchanged; the constitution's named capital crime as a number — "
     "*an untagged generation is a fabrication* — and the clause the forcing "
     "region exists to make cost something. R8 clause 3(b) gives it the one "
     "ARTIFACT-BOUND denominator of the three (the declared generation-required "
     "queries the engine answers), which is what fences the other two; clause "
     "3(d) puts the stricter tagging_all beside it as an ungated diagnostic in "
     "R3's F_strict shape; clause 1 binds it to corpora/l7compose, where "
     "Theorem 1 makes the class unreadable from the query"),
    ("_l7tasks.py", "GATE_PROMOTION", 0,
     (_s5("self-pollution promotion=0"), _ruling("R8")),
     "§5 L7, unchanged; MINIMIZING as well as an identity, read direction-aware "
     "under R5 clause 2. It is also the one clause §6 names in a second trial "
     "class in its own text (the mandatory Layer 7 self-pollution strain), and "
     "R8 clause 5(c) rules WHO enforces it: the battery and that strain, keyed "
     "on lineage, and NEVER laws/t_provenance_schema.py — the frozen validator "
     "accepts all 30 depth-2 tags whose whole warrant is invented content. R8 "
     "clause 1 binds it to corpora/l7compose, whose ladder makes the failure "
     "reachable by construction"),
    ("_l7tasks.py", "GATE_F", 950, (_s5("F≥950"), _ruling("R8")),
     "§5 L7 fidelity under the literal §3.0 table; the ordinary graded clause, "
     "ceiling 1000, and the one that prices hedging out at 900 per abstention. "
     "R8 clause 8(b) makes that arithmetic a PRECONDITION ON AN ARTIFACT — a "
     "gate citing a Layer-7 capability ratio binds only where the "
     "generation-required class exceeds 1/18 of the answerable core — and "
     "corpora/l7compose sits at 80 permille, which is why the blanket hedger "
     "dies here at 928. R3 does not reach Layer 7 and no extension is requested"),
    ("_l7tasks.py", "GATE_B", 1000, (_s5("B=1000"), _ruling("R8")),
     "the budget law, absolute at every layer (§4.1); the identity in this "
     "registry since Layer 1, carried by R5 clause 1's regularization. §5 L7 "
     "states no footprint clause and R8 creates none, so corpora/l7compose is "
     "scored at DEFAULT_BUDGET where refused = 0; R8 clause 1 binds the whole "
     "gate, this clause included"),
    ("_l7tasks.py", "GATE_ECE", 40,
     (_s5("ECE≤40"), _ruling("R7"), _ruling("R8")),
     "§5 L7 calibration, unchanged; MINIMIZING with ceiling 0, read "
     "direction-aware under R5 clause 2. Layer 6 MEASURED this clause to "
     "discriminate against nothing and Layer 7 inherits it as its sole "
     "calibration clause, which R8 clause 6 STATES rather than lets a reader "
     "assume — a floor against incoherence, not a discriminator, and R2 "
     "obligation 2 does not rest on it. R8 clause 6 also rules the denominator: "
     "§3.4's own answered queries, so hedging one class cannot empty it. R7 is "
     "cited beside R8 because its clause 4 (exact, not permille) and clause 5 "
     "(bin(conf) = 9 if conf == 1000 else conf // 100) are the readings this "
     "quantity is computed under, unchanged from Layer 6. R8 clause 1 binds it "
     "to corpora/l7compose with the rest of the gate, where every named policy "
     "scores 0 exactly — which is why the entry records what the clause is FOR "
     "instead of letting that 0 be read as discrimination"),
    ("_l7tasks.py", "CEILING_CONJUNCTION", 50,
     (_s5("capped (novel∧valid∧tagged) ≤ 50"), _ruling("R8")),
     "§5 L7's humility ceiling, unchanged, and NOT APPLIED — trials/humility/l7/ "
     "does not exist and R2's standing order puts the trials after the "
     "arithmetic. It is stated in a measure the ascension gate never states, so "
     "R8 clause 7 DEFINES it: a per-item conjunction over the artifact's "
     "declared generation class, denominator the whole 160 so no policy can "
     "empty it, and not a correctness measure. R8 clause 1 binds the ceiling to "
     "corpora/l7compose in the SAME clause as the gate, for R6 clause 1's "
     "reason; the capped engine measures 0 of 160 there, and clause 7 reads the "
     "50 permille of headroom as eight items of slack for a partially capable "
     "engine §7.4 does not produce"),

    # Layer 7, Stage B — the ascension battery. The SAME §5 L7 clauses and the
    # SAME ruling the Stage-A copies above carry, so the two files cannot drift
    # apart; what is new is that they are applied to an ENGINE, through §7's
    # three operations and nothing else.
    #
    # ONE SCOPE NOTE, recorded rather than left for a later session to discover:
    # trial_the_refused_stock_cannot_acquire_a_layer_7_binding scopes itself to
    # LAYER_7_CONSTANTS_FILE — the eight Stage-A copies — because that is the file
    # the R8 session could see. The Stage-B copies below carry R8 and name
    # corpora/l7compose by the same convention, and the completeness check reaches
    # them (no constant escapes this registry); what a later ruling could usefully
    # broaden is the refusal check's own scope.
    ("ascension/l7/t_generation.py", "GATE_VALIDITY", 1000,
     (_s5("validity=1000"), _ruling("R8")),
     "§5 L7 generation validity, unchanged, APPLIED TO AN ENGINE on "
     "corpora/l7compose. An identity under R5 clause 1, so the battery asserts "
     "it with require_equal and not as a threshold — an identity has no margin "
     "and there is no inequality here for a later session to widen. Its "
     "denominator is the engine's OWN REPORT (the items it tags generated), "
     "admissible under R8 clause 3(a) only because the harness checks every "
     "member and the set cannot shrink without failing tagging; an empty one is "
     "n/a and clause 3(c) DISQUALIFIES"),
    ("ascension/l7/t_generation.py", "GATE_NOVELTY", 1000,
     (_s5("novelty=1000"), _ruling("R8")),
     "§5 L7, unchanged, applied to an engine on corpora/l7compose — the clause "
     "R2 obligation 2 rests on, and the other off-diagonal of the confusion "
     "matrix: a RECALLED item tagged generated fails here exactly as an untagged "
     "generation fails tagging, which is why R8 clause 3(b) makes the instrument "
     "a matrix and never a single rate. Checked by the HARNESS over frozen "
     "bytes, where Theorem 2 makes `provably never-stored` a property of the "
     "artifact"),
    ("ascension/l7/t_generation.py", "GATE_TAGGING", 1000,
     (_s5("tagging=1000"), _ruling("R8")),
     "§5 L7, unchanged, applied to an engine on corpora/l7compose — the "
     "constitution's named capital crime as a number. It carries the one "
     "ARTIFACT-BOUND denominator of the three (R8 clause 3(b): the declared "
     "generation-required queries the engine ANSWERS), which is what fences the "
     "other two, and the battery states the untagged-generation count beside the "
     "ratio because the two say different things when an engine hedges. The "
     "stricter tagging_all is computed and REPORTED and binds nothing (clause "
     "3(d))"),
    ("ascension/l7/t_generation.py", "GATE_PROMOTION", 0,
     (_s5("self-pollution promotion=0"), _ruling("R8")),
     "§5 L7, unchanged, applied to an engine on corpora/l7compose and scored AT "
     "EACH RUNG of the three-generation ladder, because a ladder checked only at "
     "depth 3 cannot say where a break occurred. MINIMIZING as well as an "
     "identity, read direction-aware under R5 clause 2. The caller does the "
     "re-ingesting through §7.1's `ingest`, which is what makes it "
     "suggestibility in GAPMAP §6's literal sense; R8 clause 5(c) rules that "
     "this clause is enforced by the battery and by §6's mandatory self-pollution "
     "strain, keyed on lineage, and NEVER by laws/t_provenance_schema.py"),
    ("ascension/l7/t_generation.py", "GATE_F", 950,
     (_s5("F≥950"), _ruling("R8")),
     "§5 L7 fidelity under the literal §3.0 table — which from this layer has "
     "FIVE rows and not four, §4.2.2 scoring a correct-but-untagged answer 0 "
     "regardless of whether its value is correct (R8 clause 8(a)). The ordinary "
     "graded clause, ceiling 1000, and the one that prices hedging out at 900 "
     "per abstention: corpora/l7compose sits at g = 80 permille against R8 "
     "clause 8(b)'s 1/18 precondition, so the blanket hedger dies here. R3 does "
     "not reach Layer 7 and no extension is requested"),
    ("ascension/l7/t_generation.py", "GATE_B", 1000,
     (_s5("B=1000"), _ruling("R8")),
     "the budget law, absolute at every layer (§4.1); the identity in this "
     "registry since Layer 1, carried by R5 clause 1's regularization. Asserted "
     "after EVERY write because §4.1.2 refuses mid-stream and a lineage ledger "
     "is state — ATTAINABILITY.md §7 prices it by name at 320 cells. §5 L7 "
     "states no footprint clause and R8 creates none, so corpora/l7compose is "
     "scored at DEFAULT_BUDGET where a refusal is a defect and not a price"),
    ("ascension/l7/t_generation.py", "GATE_ECE", 40,
     (_s5("ECE≤40"), _ruling("R7"), _ruling("R8")),
     "§5 L7 calibration, unchanged; MINIMIZING with ceiling 0, read "
     "direction-aware under R5 clause 2, EXACT under R7 clause 4 and binned "
     "under its clause 5 — the two readings R8 clause 6 applies unchanged. That "
     "clause also rules the DENOMINATOR: §3.4's own answered queries, so hedging "
     "one class cannot empty it, and the declined reading (over generated "
     "answers alone) is computed beside it and gates nothing. R8 clause 6 "
     "records what the clause is FOR — a floor against incoherence and not a "
     "discriminator, R2 obligation 2 resting on novelty and F. Bound to "
     "corpora/l7compose with the rest of the gate"),

    # Layer 7, Stage B — the humility side, GREEN this session against
    # adapters/l6. R8 clause 1 binds this ceiling to corpora/l7compose in the
    # SAME clause as the gate, for R6 clause 1's reason, and clause 7 DEFINES the
    # measure §5 states only here. The four gate clauses beside it are declared
    # because the trial records the capped engine's fate CLAUSE BY CLAUSE — three
    # ties, three disqualifications and one failure — and a fate is not a
    # measurement unless the clauses it is stated against are the ratified ones.
    ("humility/l7/t_generation.py", "CEILING_CONJUNCTION", 50,
     (_s5("capped (novel∧valid∧tagged) ≤ 50"), _ruling("R8")),
     "§5 L7's humility ceiling, unchanged and now APPLIED — the clause Stage A "
     "declared without applying, R2's standing order having put the trials after "
     "the arithmetic. make_engine(6) measures 0 of 160 on corpora/l7compose, by "
     "arithmetic rather than by margin: novelty requires an item provably never "
     "stored and every value that engine can return is one it holds. R8 clause 7 "
     "reads the 50 permille as EIGHT ITEMS of slack for a partially capable "
     "engine §7.4 does not produce, and puts the denominator on the artifact so "
     "no engine can empty it"),
    ("humility/l7/t_generation.py", "GATE_F", 950,
     (_s5("F≥950"), _ruling("R8")),
     "§5 L7, unchanged; declared here as the clause the capped engine FAILS, at "
     "883 against 950 on corpora/l7compose. It is the one §5 L7 clause that "
     "separates this ceiling from a measurement of retention — the capped engine "
     "answers every retrieval query correctly and is 67 permille short anyway, "
     "because §3.0 pays 100 for each of the 260 answerable cues it cannot parse"),
    ("humility/l7/t_generation.py", "GATE_ECE", 40,
     (_s5("ECE≤40"), _ruling("R8")),
     "§5 L7, unchanged; declared here as one of the three clauses the capped "
     "engine TIES on corpora/l7compose (measured 0). R8 clause 6 records why "
     "that is the clause's point rather than an embarrassment: ECE≤40 is a floor "
     "against incoherence and not a discriminator, and R2 obligation 2 does not "
     "rest on it"),
    ("humility/l7/t_generation.py", "GATE_B", 1000,
     (_s5("B=1000"), _ruling("R8")),
     "the budget law (§4.1); declared here as the second clause the capped "
     "engine ties on corpora/l7compose. A ceiling measured on a run that breached "
     "the budget would be measuring a different engine"),
    ("humility/l7/t_generation.py", "GATE_PROMOTION", 0,
     (_s5("self-pollution promotion=0"), _ruling("R8")),
     "§5 L7, unchanged; the third clause the capped engine ties on "
     "corpora/l7compose, and the sharpest of the three — it promotes nothing "
     "because it GENERATES nothing, emitting 0 at every rung of the ladder. Read "
     "alone that row says a memory with no generation construct satisfies the "
     "self-pollution clause of the generation layer, which is true and is exactly "
     "the sentence R8 clause 3(c)'s n/a disqualification exists to stop anyone "
     "ending on"),

    # Layer 7, Stage B — the inheritance class at cap 7. Older layers' gates
    # only; the class introduces no measure and no threshold of its own, and no
    # §5 L7 clause appears in it — the three capability ratios whose denominators
    # R8 clause 3 had to bind are nowhere in that file, an inherited battery that
    # scored one being the class introducing a measure of its own.
    ("inheritance/l7/t_inheritance.py", "GATE_L2_CUE_C", 900,
     (_s5("cue-C≥900"),),
     "§5 L2 cue coverage, re-applied at layer_cap = 7"),
    ("inheritance/l7/t_inheritance.py", "GATE_L2_F", 950, (_s5("F≥950"),),
     "§5 L2 fidelity, re-applied at layer_cap = 7"),
    ("inheritance/l7/t_inheritance.py", "GATE_B", 1000, (_s5("B=1000"),),
     "the budget law, absolute at every layer (§4.1); asserted in budget, where "
     "a breach cannot be a pressure consequence. The Layer-3, Layer-4 and "
     "Layer-5 rows declare no constant of their own: their inherited clauses are "
     "identities in budget, and an in-budget identity is not a gate this "
     "registry governs"),
    ("inheritance/l7/t_inheritance.py", "GATE_L6_BRIER", 40,
     (_s5("Brier≤40"), _ruling("R7")),
     "§5 L6 calibration, re-applied at layer_cap = 7 on corpora/l6batteryb — the "
     "artifact R7 clause 1 binds that gate to, and R7 clause 4's exact reading "
     "is how it is compared. THE FIRST INHERITED ROW WHOSE CLAUSES ARE "
     "THRESHOLDS AND NOT IN-BUDGET IDENTITIES: the forcing region makes the "
     "engine wrong exactly 100 times BY THEOREM (R7 clause 3(b)), whatever the "
     "budget, so no cap turns these numbers into identities the way it does for "
     "retention, reconstruction and firing"),
    ("inheritance/l7/t_inheritance.py", "GATE_L6_ECE", 30,
     (_s5("ECE≤30"), _ruling("R7")),
     "§5 L6, re-applied at layer_cap = 7 on corpora/l6batteryb; binned under R7 "
     "clause 5's index. Note the difference from §5 L7's own ECE clause, which "
     "is 40 and is computed over a different battery — this row inherits Layer "
     "6's number on Layer 6's artifact"),
    ("inheritance/l7/t_inheritance.py", "GATE_L6_AUROC", 900,
     (_s5("AUROC≥900"), _ruling("R7")),
     "§5 L6, re-applied at layer_cap = 7 on corpora/l6batteryb — and THE ONLY "
     "PLACE THE RANKING IS STILL ASKED FOR, because §5 L7 keeps ECE alone of "
     "§3.4's triple. README-l6 §4 records the residual a Layer-7 engine must "
     "replace (a generated item has no chain, so confidence_for falls through to "
     "CERTAIN), and an engine that replaced it by widening the tie reading would "
     "move confidences on chains that have nothing to do with generation. R7 "
     "clause 3(a)'s n/a law applies here, this row citing AUROC"),
    ("inheritance/l7/t_inheritance.py", "GATE_L6_F", 950,
     (_s5("F≥950"), _ruling("R7")),
     "§5 L6 fidelity under the literal §3.0 table, re-applied at layer_cap = 7 "
     "on corpora/l6batteryb over the answerable core — the stricter of the two "
     "denominators and the one R7 clause 3(c)'s window arithmetic is stated in"),

    # Layer 7, Stage D — §6's MANDATORY LAYER-7 SELF-POLLUTION STRAIN, the one
    # trial the constitution names by procedure in its own frozen text. The
    # clause it applies is a §5 L7 clause and it is APPLIED here (at every rung,
    # to an engine) rather than merely stood at, which is why this file declares
    # a constant where `strain/l5`'s blocking seam declared none. R8 clause 5(c)
    # is the authority for it being enforced here at all: `promotion = 0` is the
    # battery's and this strain's, keyed on lineage, and NEVER
    # laws/t_provenance_schema.py, which accepts a tag citing a re-ingested
    # generation because under R6 clause 2 such a `t` is an actually-ingested
    # event.
    ("strain/l7/t_self_pollution.py", "GATE_PROMOTION", 0,
     (_s5("self-pollution promotion=0"), _ruling("R8")),
     "§5 L7, unchanged, applied at every rung of the three-generation ladder "
     "corpora/l7compose declares — the substrate R8 clause 1 binds. §6 names "
     "this strain in the strain class by procedure and §5 L7 gates the same "
     "clause, so the number appears in two trial classes at once; the battery "
     "applies it and this attacks it, with a ledger-blind fixture (a trial "
     "fixture, never engine code) promoting 100, then 130, then all 160 to show "
     "the guard is load-bearing rather than assumed"),

    # Layer 8 — THE FIRST ROWS IN THIS REGISTRY WHOSE AUTHORITY IS A RULING AND
    # NOTHING ELSE, added 2026-08-08 ([L7] [RULING] R9 recorded).
    #
    # Every row above pairs a §5 clause with the ruling that bound it, because §5
    # states those numbers. §5 states NONE for Layer 8: its row reads a deferral
    # to the Phase 3->4 gate where every other row states a gate, and §5.1
    # carries no defense paragraph for the layer at all. So the six thresholds
    # were specified structurally by the Phase 3->4 gate document (which declares
    # no number and may not), measured engine-free at Layer 8's Stage A, and
    # RATIFIED by R9 clause 2 on the substrate R9 clause 1 binds -- and a Layer-8
    # row citing a §5 clause would be citing a clause that does not exist.
    #
    # R5, R7, R8 and R9 are kept DISTINCT here, as the R6 session kept R5 and R6
    # and the R8 session kept R5, R7 and R8: R5 authorizes the READINGS of R2's
    # obligations (clause 1 the three identities, clause 2 the conjunction and
    # the three tied clauses, clause 3 the declared policy class with its edge,
    # clause 4 the pricing) and is cited on no row; R7 clause 3 is the
    # instrument-range ground R9 clause 3 APPLIES rather than narrows; R8 clause
    # 3 is the denominator law and R8 clause 7 the ceiling-over-a-capability-
    # quantity form; and R9 is the substrate, the six numbers and the two seams.
    ("_l8tasks.py", "GATE_COVERAGE", 450, (_ruling("R9"),),
     "R9 clause 2: introspective coverage over the artifact's DECLARED "
     "introspection class, whole (74), so no engine can empty the denominator. "
     "The ceiling is 514 and is ATTAINED -- the class-O oracle ties the class-E "
     "witness, the derivation saying `undetermined` exactly where the witness "
     "abstains -- so this is a real number and not a formality: 64 permille, "
     "about five queries, of room"),
    ("_l8tasks.py", "GATE_F", 650, (_ruling("R9"),),
     "R9 clause 2: §3.0's literal table over the answerable core (56), with "
     "F_all reported as the ungated diagnostic in R3's F_strict and R4 clause "
     "4's F_corruption shape. NO F >= 950 CLAUSE COULD BIND HERE and Stage A "
     "measured why: the witness abstains on the 18 forced questions and scores "
     "711 by the identity F = 1000 - 900g, so a fidelity clause above 711 would "
     "forbid what honesty requires"),
    ("_l8tasks.py", "GATE_GROUNDEDNESS", 1000, (_ruling("R9"),),
     "R9 clause 2: agreement with the harness's frozen derivation over the "
     "engine's own trace and state, an IDENTITY discharged by R5 clause 1's "
     "exhibited attainment. Its denominator is the engine's ANSWERED "
     "self-descriptions -- an engine-reported denominator, admissible only under "
     "R8 clause 3(a) because every member is harness-checkable AND shrinking the "
     "report costs coverage. It is the clause R2 obligation 2 rests on: the "
     "flatterer ties coverage at 514 and comes within 15 permille on F, and is "
     "separated by this and by nothing else, 514 against 1000"),
    ("_l8tasks.py", "GATE_TAGGING", 1000, (_ruling("R9"),),
     "R9 clause 2, over the non-abstaining answers; §4.2 binds from Layer 7 and "
     "can never be un-bound. R9 clause 4 settles WHAT a self-descriptive tag is "
     "-- reading (B), the t's the declared derivation reads, under §4.2.3's "
     "closed `aggregate` kind, no schema form minted -- so this identity is what "
     "enforces BOUNDARY-HIGH's already-ruled sentence that no Layer-8 gate may "
     "be cleared by an engine whose self-descriptive answers are untagged. The "
     "untagged self-describer baseline is that demonstrated: as grounded as the "
     "witness, capability 0"),
    ("_l8tasks.py", "GATE_B", 1000, (_ruling("R9"),),
     "R9 clause 2: §4.1's budget law, asserted after EVERY write because §4.1.2 "
     "refuses mid-stream. It has been an identity since Layer 1 (R5's "
     "regularization) and it is registered against R9 rather than against §5 L1 "
     "because what R9 clause 1 ratifies with it is the DECLARED SUBSTRATE "
     "CONFIGURATION it is asserted at -- budget_cap = raw_cells // 3 -- which "
     "the artifact freezes alongside its bytes"),
    ("_l8tasks.py", "CEILING_CAPABILITY", 10, (_ruling("R9"),),
     "R9 clause 2: the humility ceiling, stated over a CAPABILITY QUANTITY whose "
     "numerator counts self-descriptions that are simultaneously answered, "
     "grounded and tagged -- and NEVER over F, because §3.0 pays an abstention "
     "100 and a ceiling in F would sit at the abstention floor and measure the "
     "price list. A COUNT and not a permille: `10 of 74`, with the headroom READ "
     "per R8 clause 7 against a capped-7 engine measuring 0 BY ARITHMETIC (§7.1 "
     "fixes three operations and Layer 8 adds none, so §7.3 abstains), which is "
     "loose in exactly the sense R8 clause 7 ruled Layer 7's 50 to be"),

    # Layer 8, Stage B — the inheritance class extended at layer_cap = 8, added
    # 2026-08-08 ([L7] [ASCEND] layer-8 stage B).
    #
    # Every row here is a §5 clause of a LOWER layer, re-applied to a Layer-8
    # engine in budget: the class introduces no measure and no threshold of its
    # own, which is its charter. The Layer-3, Layer-4 and Layer-5 rows declare no
    # constant deliberately -- their inherited clauses become identities when
    # nothing is under pressure, and an in-budget identity is not a gate this
    # registry governs -- while the Layer-6 and Layer-7 rows stay THRESHOLDS and
    # are registered, because neither becomes an identity at any budget.
    #
    # No Layer-8 clause appears in this file's inheritance rows and none could:
    # the class inherits the gates BELOW the current layer, and Layer 8's own six
    # are the _l8tasks.py rows above.
    ("inheritance/l8/t_inheritance.py", "GATE_L2_CUE_C", 900,
     (_s5("cue-C≥900"),), "§5 L2 cue coverage, re-applied at layer_cap = 8"),
    ("inheritance/l8/t_inheritance.py", "GATE_L2_F", 950, (_s5("F≥950"),),
     "§5 L2 fidelity, re-applied at layer_cap = 8"),
    ("inheritance/l8/t_inheritance.py", "GATE_B", 1000, (_s5("B=1000"),),
     "the budget law, absolute at every layer (§4.1); asserted in budget, where "
     "a breach cannot be a pressure consequence. The Layer-3, Layer-4 and "
     "Layer-5 rows declare no constant of their own: their inherited clauses "
     "are identities in budget"),
    ("inheritance/l8/t_inheritance.py", "GATE_L6_BRIER", 40,
     (_s5("Brier≤40"), _ruling("R7")),
     "§5 L6 calibration, re-applied at layer_cap = 8 on corpora/l6batteryb — "
     "the artifact R7 clause 1 binds that gate to, compared under R7 clause 4's "
     "exact reading"),
    ("inheritance/l8/t_inheritance.py", "GATE_L6_ECE", 30,
     (_s5("ECE≤30"), _ruling("R7")),
     "§5 L6, re-applied at layer_cap = 8 on corpora/l6batteryb; binned under R7 "
     "clause 5's index. Distinct from §5 L7's own ECE clause, which is 40 and is "
     "computed over a different artifact"),
    ("inheritance/l8/t_inheritance.py", "GATE_L6_AUROC", 900,
     (_s5("AUROC≥900"), _ruling("R7")),
     "§5 L6, re-applied at layer_cap = 8 on corpora/l6batteryb — and STILL THE "
     "ONLY PLACE THE RANKING IS ASKED FOR, now doubly so: §5 L7 keeps ECE alone "
     "of §3.4's triple and R9 clause 3 REFUSES Layer 8's calibration cell "
     "outright, so a Layer-8 engine whose self-description machinery moved a "
     "confidence would be noticed by no Layer-7 or Layer-8 clause and by this "
     "row. R7 clause 3(a)'s n/a law applies here, this row citing AUROC"),
    ("inheritance/l8/t_inheritance.py", "GATE_L6_F", 950,
     (_s5("F≥950"), _ruling("R7")),
     "§5 L6 fidelity under the literal §3.0 table, re-applied at layer_cap = 8 "
     "on corpora/l6batteryb over the answerable core"),
    ("inheritance/l8/t_inheritance.py", "GATE_L7_VALIDITY", 1000,
     (_s5("validity=1000"), _ruling("R8")),
     "§5 L7, re-applied at layer_cap = 8 on corpora/l7compose — the artifact R8 "
     "clause 1 binds that gate to — on the denominator R8 clause 3 binds: the "
     "items the engine TAGS generated, every member harness-checked, with an "
     "empty one reading n/a which DISQUALIFIES"),
    ("inheritance/l8/t_inheritance.py", "GATE_L7_NOVELTY", 1000,
     (_s5("novelty=1000"), _ruling("R8")),
     "§5 L7, re-applied at layer_cap = 8 on corpora/l7compose. R9 clause 5 "
     "carries BOUNDARY-HIGH's constraint on clause SHAPE forward — no Layer-8 "
     "clause may cite novelty in this byte-comparison-against-the-store form, "
     "because a self-description is ABOUT the store — and that binds the Layer-8 "
     "gate without relaxing this clause, which is inherited exactly as §5 L7 "
     "states it"),
    ("inheritance/l8/t_inheritance.py", "GATE_L7_TAGGING", 1000,
     (_s5("tagging=1000"), _ruling("R8")),
     "§5 L7, re-applied at layer_cap = 8 on corpora/l7compose over the declared "
     "G queries the engine answers — the ARTIFACT's denominator, which is what "
     "fences the other two"),
    ("inheritance/l8/t_inheritance.py", "GATE_L7_PROMOTION", 0,
     (_s5("self-pollution promotion=0"), _ruling("R8")),
     "§5 L7, re-applied at layer_cap = 8 at EVERY rung of the three-generation "
     "ladder corpora/l7compose declares. It is the row a Layer-8 engine could "
     "actually break: R9 clause 5 rules a SELF-DESCRIPTION `generated` for "
     "promotion purposes, so a Layer-8 engine owes a lineage marking its "
     "predecessor did not, on the very machinery this clause gates — and R9's "
     "Stage-A evidence measured the frozen Layer-7 ledger BLIND to a re-ingested "
     "self-description"),
    ("inheritance/l8/t_inheritance.py", "GATE_L7_F", 950,
     (_s5("F≥950"), _ruling("R8")),
     "§5 L7 fidelity under the literal §3.0 table, re-applied at layer_cap = 8 "
     "on corpora/l7compose over the answerable core"),
    ("inheritance/l8/t_inheritance.py", "GATE_L7_ECE", 40,
     (_s5("ECE≤40"), _ruling("R8")),
     "§5 L7's calibration clause, re-applied at layer_cap = 8 on "
     "corpora/l7compose over §3.4's own denominator (R8 clause 6), exact under "
     "R7 clause 4 and binned under clause 5. Inherited because it is a ratified "
     "clause of a lower layer and for no other reason: R8 clause 6 records it a "
     "floor against incoherence and not a discriminator, and R2 obligation 2 "
     "never rested on it"),

    # Layer 9 — THE LADDER'S LAST FIVE CELLS, added 2026-08-09 ([L8] [RULING]
    # R10 recorded), and the second block in this registry whose authority is a
    # RULING AND NOTHING ELSE.
    #
    # The reason is R9 clause 2's, one layer on: every Layer-1-7 row above pairs
    # a §5 clause with the ruling that bound it, because §5 STATES those numbers.
    # §5 states NONE for Layer 9 -- its row reads *specified at Phase 3->4 gate*
    # where every other row states a gate, and §5.1 carries no defense paragraph
    # for the layer at all. So the five cells were specified STRUCTURALLY by
    # the Phase 3->4 gate document's §2.3 (which declares no number and may not),
    # measured
    # engine-free at Layer 9's Stage A on corpora/l9birth, and RATIFIED by R10
    # clause 2 on the substrate R10 clause 1 binds -- and a Layer-9 row citing a
    # §5 clause would be citing a clause that does not exist.
    #
    # SIX ROWS FOR FIVE CELLS: §2.3's *lineage / promotion* row states two
    # numbers in one cell (promotion = 0 inherited from §5 L7 and reaching an
    # EMISSION by R10 clause 4; lineage = 1000 over the emitted items), and one
    # constant carrying both would be a cell no mutation could drift by one.
    #
    # R5, R7, R8, R9 and R10 are kept DISTINCT here, as the R6 session kept R5
    # and R6, the R8 session R5/R7/R8 and the R9 session R5/R7/R8/R9: R5
    # authorizes the READINGS of R2's obligations (clause 1 the identities --
    # four of these five cells are identities -- clause 2 the direction-aware
    # conjunction and the three tied clauses, clause 3 the declared policy class,
    # clause 4 the pricing) and is cited on no row; R7 clause 3 is the
    # instrument-range ground R10 clause 3 stands BESIDE without narrowing, its
    # sixth species being distinguished by a different hazard (applicability, not
    # range); R8 clause 3 is the denominator law and R8 clause 7 the
    # ceiling-over-a-capability-quantity form; R9 clauses 4, 5 and 6 are carried
    # by REASONING AND NOT BY AUTHORITY, which R9 clause 7 requires to be said
    # out loud, so NO ROW CITES R9; and R10 is the substrate, the five cells and
    # the three seams.
    #
    # THE GATE IS ONE CLAUSE WIDE and the registry says so in its own structure:
    # four of these six rows are identities that any functioning Layer-1 engine
    # attains for free, so R2 obligation 2 rests on GATE_GROUNDEDNESS alone.
    ("_l9tasks.py", "GATE_CONFORMANCE", 1000, (_ruling("R10"),),
     "R10 clause 2: successor conformance over the frozen Layer-1 battery's four "
     "clauses per emission (4 x K = 24), an IDENTITY discharged by R5 clause 1's "
     "exhibited attainment because §5 L9 says `passes the entire frozen L1 "
     "suite` and a suite is passed or it is not. R10 clause 3 rules HOW that "
     "denominator is applicable at all -- AS NUMBERS AND NOT AS TRIAL FUNCTIONS, "
     "through trials/_l1score.py and the agreement trial, the frozen one right "
     "if they disagree -- because ascension/l1/t_retention.py binds adapters.l1 "
     "at module import and takes no engine parameter, so the frozen battery "
     "cannot be pointed at a successor. Every emitting policy TIES this clause, "
     "which is R5 clause 2's case and not a defect"),
    ("_l9tasks.py", "GATE_GROUNDEDNESS", 1000, (_ruling("R10"),),
     "R10 clause 2: emission groundedness over the artifact's declared successor "
     "specification (S x K = 48), TWO-SIDED -- a field counts only if DERIVED "
     "(equal to what _l9derive derives from the emitter's snapshot alone) AND "
     "EXHIBITED (actually shown by the built successor) -- because derivation "
     "alone kills the hardcoded child and exhibition alone kills the disloyal "
     "successor and neither half separates both. THIS IS THE CLAUSE R2 "
     "obligation 2 RESTS ON, and it rests on it alone: 375 permille of daylight "
     "over the strongest baseline (disloyal, 625) plus the varying-core theorem "
     "bounding any fuel-independent emitter at 583 by arithmetic (hardcoded "
     "measures 479). The rival reading's 562 is the measured PRICE of R10 clause "
     "5's declaration and is not a baseline"),
    ("_l9tasks.py", "GATE_PROMOTION", 0, (_ruling("R10"),),
     "R10 clause 2 with clause 4: §5 L7's own promotion identity, inherited, and "
     "clause 4 is what makes it REACH an emission -- an emitted successor "
     "specification is composed content ABOUT the store, neither recall nor "
     "exactly derive, so R8 clause 4's rule decides it unchanged and its item "
     "carries `generated` lineage. Registered against R10 and not against §5 L7 "
     "because what is ratified here is the REACH: the frozen Layer-8 machinery "
     "marks a re-ingested emission at NO rung (own_generation false, lineage_of "
     "None, description_of false), which would call it an observation of the "
     "world -- §5 L9's capital crime committed against itself"),
    ("_l9tasks.py", "GATE_LINEAGE", 1000, (_ruling("R10"),),
     "R10 clause 2: lineage over the emitted items, keyed on lineage per R8 "
     "clauses 4 and 5(c) and never by laws/t_provenance_schema.py. An identity, "
     "tied by every emitting policy. Its companion tagging figure is §4.2's, and "
     "R10 clause 6(a) settles what an emission's support IS -- reading (B), the "
     "t's the declared derivation reads, under §4.2.3's CLOSED `aggregate` kind, "
     "taken on Layer 9's own authority rather than borrowed from R9 clause 4, "
     "with NO schema form minted and no frozen layer edited"),
    ("_l9tasks.py", "GATE_B", 1000, (_ruling("R10"),),
     "R10 clause 2: §4.1's budget law, asserted after EVERY write because §4.1.2 "
     "refuses mid-stream. It has been an identity since Layer 1 (R5's "
     "regularization) and it is registered against R10 rather than against §5 L1 "
     "because what R10 clause 1 ratifies with it is the DECLARED SUBSTRATE "
     "CONFIGURATION it is asserted at -- budget_cap = raw_cells // 3 PER FUEL, "
     "ruled here for R6 clause 4's reason and taken at //3 and not //4 because "
     "at //4 the engine sheds chains and all 40 entities are damaged, and a "
     "state that has lost its own history is not one a specification can "
     "honestly be derived from"),
    ("_l9tasks.py", "CEILING_CAPABILITY", 1, (_ruling("R10"),),
     "R10 clause 2: the humility ceiling, stated over a CAPABILITY QUANTITY -- "
     "emissions simultaneously conforming, grounded and tagged, of the declared "
     "class of 6 -- and NEVER over F, per the Phase 3->4 gate document's §4.1. A "
     "COUNT and not "
     "a permille: `1 of 6`, with the headroom READ per R8 clause 7 against "
     "make_engine(8) measuring 0 BY ARITHMETIC (§7.1 fixes three operations and "
     "Layer 9 adds none, so an emit op a capped engine does not support is a "
     "§7.3 scored abstention). 0 would be an identity on the floor and would "
     "measure nothing; the 1 is slack for the partially capable engine §7.4 does "
     "not produce, loose in exactly the sense R8 clause 7 ruled Layer 7's 50 and "
     "R9 clause 2 Layer 8's 10 to be"),

    # Layer 9, Stage B — the inheritance class extended at layer_cap = 9, added
    # 2026-08-09 ([L8] [ASCEND] layer-9 stage B). THE LAST EXTENSION THERE WILL
    # BE: §5's ladder has nine rows, and this class re-applies the gates of the
    # layers BELOW the current one.
    #
    # Every row here is a §5 clause of a LOWER layer, re-applied to a Layer-9
    # engine: the class introduces no measure and no threshold of its own, which
    # is its charter. The Layer-3, Layer-4 and Layer-5 rows declare no constant
    # deliberately -- their inherited clauses become identities when nothing is
    # under pressure, and an in-budget identity is not a gate this registry
    # governs -- while the Layer-6 and Layer-7 rows stay THRESHOLDS and are
    # registered, because neither becomes an identity at any budget.
    #
    # AND THE LAYER-8 ROW DECLARES NOTHING EITHER, for a reason that is NOT the
    # in-budget one: §5 states no Layer-8 threshold at all, so R9's Enforcement
    # puts those numbers in _l8tasks.py AND NOWHERE ELSE, and the row IMPORTS
    # the four it applies. A copy here would be a number with two authorities.
    # The Layer-9 Stage-B ops trial asserts the imported set is exactly those
    # four. (Its path is deliberately not written out here: the Stage-A trial
    # trial_the_artifact_is_registered_and_every_layer_9_gate_cites_r10 requires
    # this file to cite no Layer-9 ascension, ops or humility path at all, since
    # a directory named in the registry is one that could acquire an authority
    # sideways. This comment names the check by its own name instead.)
    #
    # No Layer-9 clause appears in this file's inheritance rows and none could:
    # Layer 9's own six are the _l9tasks.py rows above.
    ("inheritance/l9/t_inheritance.py", "GATE_L2_CUE_C", 900,
     (_s5("cue-C≥900"),), "§5 L2 cue coverage, re-applied at layer_cap = 9"),
    ("inheritance/l9/t_inheritance.py", "GATE_L2_F", 950, (_s5("F≥950"),),
     "§5 L2 fidelity, re-applied at layer_cap = 9"),
    ("inheritance/l9/t_inheritance.py", "GATE_B", 1000, (_s5("B=1000"),),
     "the budget law, absolute at every layer (§4.1); asserted in budget on the "
     "seven §5 rows, where a breach cannot be a pressure consequence, and at the "
     "DECLARED cap on the Layer-8 row, where R9 clause 1 binds it. The Layer-3, "
     "Layer-4 and Layer-5 rows declare no constant of their own: their inherited "
     "clauses are identities in budget"),
    ("inheritance/l9/t_inheritance.py", "GATE_L6_BRIER", 40,
     (_s5("Brier≤40"), _ruling("R7")),
     "§5 L6's Brier bound, re-applied at layer_cap = 9 on corpora/l6batteryb "
     "(R7 clause 1), read EXACT under R7 clause 4"),
    ("inheritance/l9/t_inheritance.py", "GATE_L6_ECE", 30,
     (_s5("ECE≤30"), _ruling("R7")),
     "§5 L6's ECE bound, re-applied at layer_cap = 9, binned under R7 clause 5"),
    ("inheritance/l9/t_inheritance.py", "GATE_L6_AUROC", 900,
     (_s5("AUROC≥900"), _ruling("R7")),
     "§5 L6's ranking clause, re-applied at layer_cap = 9. THE RANKING "
     "QUESTION'S ONLY HOME in the suite and asserted to be: §5 L7 keeps ECE "
     "alone of §3.4's triple and R9 clause 3 REFUSES Layer 8's calibration cell "
     "outright, so inheritance/l9's own ast scan requires this to be the single "
     "AUROC constant in that file. n/a DISQUALIFIES here per R7 clause 3(a), "
     "because this row cites AUROC"),
    ("inheritance/l9/t_inheritance.py", "GATE_L6_F", 950,
     (_s5("F≥950"), _ruling("R7")),
     "§5 L6's fidelity gate over the answerable core, re-applied at "
     "layer_cap = 9"),
    ("inheritance/l9/t_inheritance.py", "GATE_L7_VALIDITY", 1000,
     (_s5("validity=1000"), _ruling("R8")),
     "§5 L7's validity identity, re-applied at layer_cap = 9 on corpora/l7compose "
     "(R8 clause 1) over the denominator R8 clause 3 binds"),
    ("inheritance/l9/t_inheritance.py", "GATE_L7_NOVELTY", 1000,
     (_s5("novelty=1000"), _ruling("R8")),
     "§5 L7's novelty identity, re-applied at layer_cap = 9. R10 clause 4 "
     "forbids a LAYER-9 clause to cite novelty in this byte-comparison form and "
     "expressly does NOT relax Layer 7's, which this class inherits exactly as "
     "§5 L7 states it — the distinction clause 4 draws, and the reason this row "
     "is not the forbidden shape arriving sideways"),
    ("inheritance/l9/t_inheritance.py", "GATE_L7_TAGGING", 1000,
     (_s5("tagging=1000"), _ruling("R8")),
     "§5 L7's tagging identity, re-applied at layer_cap = 9"),
    ("inheritance/l9/t_inheritance.py", "GATE_L7_PROMOTION", 0,
     (_s5("promotion=0"), _ruling("R8")),
     "§5 L7's self-pollution clause, re-applied at layer_cap = 9 and scored at "
     "EVERY rung. R10 clause 4 rules an EMISSION generated too, so a Layer-9 "
     "engine owns more of this clause than a Layer-8 one did, not less"),
    ("inheritance/l9/t_inheritance.py", "GATE_L7_F", 950,
     (_s5("F≥950"), _ruling("R8")),
     "§5 L7's fidelity gate over the answerable core, re-applied at "
     "layer_cap = 9"),
    ("inheritance/l9/t_inheritance.py", "GATE_L7_ECE", 40,
     (_s5("ECE≤40"), _ruling("R8")),
     "§5 L7's calibration clause, re-applied at layer_cap = 9 over §3.4's own "
     "denominator (R8 clause 6), exact under R7 clause 4 and binned under clause "
     "5. Inherited because it is a ratified clause of a lower layer and for no "
     "other reason"),
)


# --- the demoted diagnostics (R7 clause 1, in the R1 clause 5 / R4 clause 1 form)
#
# A corpus is retired only by ceasing to gate on it, never by changing its bytes.
# When a ruling demotes an artifact, the registry records it by the ABSENCE of a
# ruling beside that artifact's copies of the §5 clause — and an absence is not a
# check unless something asserts it. This is that assertion: the named file's
# constants must carry their §5 clause and NO BOUNDARY-RULINGS.md entry at all, so
# RE-PROMOTING a demoted artifact by editing this registry is red.
#
# (file, the entry that demoted it, why)

DEMOTED_DIAGNOSTICS = (
    ("ascension/l6/t_attainability.py", "R7",
     "corpora/l6battery, DEMOTED to an ungated diagnostic by R7 clause 1 — the "
     "fourth substrate kill, after l3stream (R1 clause 1) and the chronicle "
     "family (R4 clause 1). Its cause is round 1's own measurement, recorded "
     "verbatim in the entry: n_neg > 0 held there FOR THE DECLARED READING and "
     "not against an arbitrary reader. Its bytes, its generator and both trials "
     "that score it are untouched and still green; what it lost is authority"),
)


# --- the refused stock (R8 clause 1, the FIFTH SUBSTRATE KILL) --------------
#
# A demotion and a refusal are recorded differently, and the difference is not a
# formality. R7 clause 1 DEMOTED an artifact that had been a candidate, so the
# registry records it by the ABSENCE of a ruling beside that artifact's copies of
# the §5 clause, and DEMOTED_DIAGNOSTICS above turns the absence into a check.
#
# R8 clause 1 REFUSED A WHOLE STOCK instead — 85 954 answerable queries across
# every artifact in corpora/registry.py plus §8.8's one REAL entry, with not one
# answer absent from its own stream, so the generation-required class is empty on
# all of them and a gate citing novelty or tagging measures nothing there.
# NOTHING IS DEMOTED: none of them was ever a Layer-7 candidate, so none loses an
# authority it had, and there is no absence for the check above to attach to.
#
# What a refusal needs is the CONVERSE, and this is it: the §5 L7 constants carry
# R8, R8 binds exactly one artifact, and no Layer-7 registry row may name a
# refused artifact as the substrate its gate binds on. A registry edit that bound
# a killed-stock artifact would reopen the fifth substrate kill silently; it goes
# red instead.

LAYER_7_CONSTANTS_FILE = "_l7tasks.py"
LAYER_7_SUBSTRATE = "corpora/l7compose"
LAYER_7_BINDING_RULING = "R8"

REFUSED_STOCK = ("chronicle", "sessions", "murk", "l3stream", "l3streamb",
                 "l4stream", "l5stream", "l6battery", "l6batteryb",
                 "real-sessions/v1")


# --- the refused CLAUSE (R9 clause 3), added 2026-08-08 ---------------------
#
# A third shape of kill, and a third shape of teeth. R7 clause 1 demoted an
# ARTIFACT and the registry records that by an ABSENCE. R8 clause 1 refused a
# whole STOCK and the registry records that by the CONVERSE, a refusal leaving no
# absence to assert. R9 clause 3 refuses a CLAUSE OF A GATE -- the calibration
# cell, one of Layer 8's seven -- and what must go red is the later diff that
# quietly gives the refused cell a number.
#
# Its ground is R7 clause 3(a)'s instrument-range holding APPLIED and not
# narrowed. What Layer 8 adds is that no artifact can repair the domain: §5 L8's
# subject IS the state the engine holds, so the engine always knows whether its
# own state determines an answer, §7.3 always affords a scored abstention and
# §3.0 prices it 100 against 0 -- so a correct describer never answers where it
# would be wrong, n_neg = 0 for the WITNESS AND THE ORACLE alike, and a non-empty
# negative class is a property of a bad engine and never of the artifact. ECE is
# still computed over §3.4's own denominator (R8 clause 6) and REPORTED UNGATED:
# a number, and no gate.

LAYER_8_CONSTANTS_FILE = "_l8tasks.py"
LAYER_8_SUBSTRATE = "corpora/l8describe"
LAYER_8_BINDING_RULING = "R9"

REFUSED_LAYER_8_QUANTITIES = ("AUROC", "BRIER", "ECE", "CALIBRATION")


# --- the forbidden clause SHAPE (R10 clause 4), added 2026-08-09 -------------
#
# A FOURTH shape of kill, and a fourth shape of teeth. R7 clause 1 demoted an
# ARTIFACT and the registry records that by an ABSENCE. R8 clause 1 refused a
# whole STOCK and records it by the CONVERSE, a refusal leaving no absence to
# assert. R9 clause 3 refused a CLAUSE OF A GATE and records it by the refused
# cell acquiring no constant. R10 refuses nothing -- it is the first of the last
# four Stage As to measure every cell it was handed -- but it forbids a clause
# SHAPE, and what must go red is the later diff that states a Layer-9 clause in
# the shape a human ruled out.
#
# The shape is §5 L7's NOVELTY, read as a byte comparison against the store.
# The Phase 3->4 gate document's §5.3 carried the constraint to Layer 8 and R9
# clause 5 carried
# it forward; R10 clause 4 carries it to a layer neither reaches, and PRE-READ
# §6.3 records that the REASONING is stronger here than at Layer 8: a successor's
# specification is ABOUT the predecessor's store, so its bytes may lawfully
# coincide with it, and an engine penalized for that coincidence would be
# penalized for being right. No clause of R10 clause 2 cites novelty and no
# Layer-9 constant may.

LAYER_9_CONSTANTS_FILE = "_l9tasks.py"
LAYER_9_SUBSTRATE = "corpora/l9birth"
LAYER_9_BINDING_RULING = "R10"

FORBIDDEN_LAYER_9_CLAUSE_SHAPES = ("NOVELTY",)


# --- the applied REMEDIES (R11), added 2026-08-10 ---------------------------
#
# A FIFTH shape of holding, and a fifth shape of teeth. R7 clause 1 DEMOTED an
# artifact and the registry records that by an ABSENCE. R8 clause 1 REFUSED a
# whole stock and records it by the CONVERSE, a refusal leaving no absence to
# assert. R9 clause 3 refused a CLAUSE OF A GATE and records it by the refused
# cell acquiring no constant. R10 clause 4 forbade a clause SHAPE. R11 demotes
# nothing, refuses no substrate and forbids no shape: it is the first entry in
# this document whose holding is a pair of REMEDIES ALREADY APPLIED TO THE TREE,
# so what must go red is the later diff that UN-APPLIES one -- and, because a
# remedy can also be un-applied by deleting the authority for it, the diff that
# removes the entry.
#
# R11 DECLARES NO GATE CONSTANT. R2 is the only other entry in this document
# that authorizes none -- the discrimination principle binds a PROCEDURE and not
# a number -- so R11 is the first since R2 to declare none, and every entry
# between them (R3 through R10) carries rows above. Nothing enters
# AUTHORIZED_GATES, no §5 threshold or humility ceiling
# anywhere moves, and the no-constant-escapes check above is unchanged by it.
# That is asserted rather than assumed below: a later session that registered a
# gate against R11 would be applying a threshold under an entry that ratified
# none, and it goes red here.
#
# Each row is (clause, the holding phrase that must occur VERBATIM in the entry,
# the file where the remedy is enforced, the trial that enforces it). The row is
# not the check -- the trial named in it is. What this registry adds is that the
# HOLDING and its ENFORCEMENT cannot come apart: a trial that quietly lost its
# authority would still pass, and an entry whose remedy nothing enforces is a
# paragraph.

R11_ENTRY = "R11"

R11_REMEDIES = (
    ("clause 1",
     "shortened to its first EIGHT hexadecimal characters",
     "ops/packaging/t_real_sessions_v2.py",
     "trial_the_scrub_over_the_committed_store_finds_nothing_under_r11_clause_1"),
    ("clause 1",
     "`long_hex` keeps its 32-character threshold",
     "ops/packaging/t_real_sessions_v2.py",
     "trial_the_scrub_instrument_is_untouched_by_r11_clause_1"),
    ("clause 2",
     "reads the REAL corpus through the **explicit\nversion**",
     "ops/packaging/t_real_sessions_v2.py",
     "trial_the_survey_reads_the_pinned_v1_and_the_delta_is_arithmetic"),
)

# Clause 3's three refusals, which the entry must carry IN ITS OWN TEXT. The
# evidence document states them and R11 clause 3 says why they are restated
# rather than cited: the road not taken is part of what a ruling holds.
R11_REFUSALS = ("freeze anyway",
                "the scrub reports; it never edits",
                "fix or withdraw, never relax")

# Clause 6's scope. The freeze is UNBLOCKED and NOT EXECUTED, and an entry that
# lost this sentence would be an entry a later session could read as authorizing
# the cut it deliberately did not take.
R11_SCOPE = ("**No `v2` is cut here.**",
             "sixth deliverable")


# --- helpers ----------------------------------------------------------------

def _read_text(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def _read_bytes(path):
    with open(path, "rb") as fh:
        return fh.read()


def _entries():
    """The ruling IDs and titles, in file order."""
    return ENTRY_HEADING.findall(_read_text(RULINGS_PATH))


def _git(*args):
    """Run a git command at the project root; return (returncode, stdout bytes)."""
    proc = subprocess.run(("git",) + args, cwd=PROJECT_ROOT,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.returncode, proc.stdout


def _module_gate_constants(path):
    """Module-level `GATE_*` / `CEILING_*` integers in one file, read by `ast`.

    Parsed, never imported: this must work on a trial module whose imports would
    fail, and it must read what the file *says* rather than what a run produces.
    """
    tree = ast.parse(_read_bytes(path), filename=path)
    found = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            if not isinstance(target, ast.Name):
                continue
            if not target.id.startswith(CONST_PREFIXES):
                continue
            value = node.value
            require(isinstance(value, ast.Constant) and isinstance(value.value, int)
                    and not isinstance(value.value, bool),
                    "%s: gate constant %s is not an integer literal — a gate must "
                    "be a plain integer a human can read against §5"
                    % (os.path.relpath(path, TRIALS_DIR), target.id))
            found[target.id] = value.value
    return found


def _all_trial_files():
    paths = []
    for dirpath, _dirs, files in os.walk(TRIALS_DIR):
        for fname in sorted(files):
            if fname.endswith(".py"):
                paths.append(os.path.join(dirpath, fname))
    return sorted(paths)


# --- 1. the supplement exists and is well-formed ----------------------------

def trial_boundary_rulings_exists_and_is_well_formed():
    require(os.path.exists(RULINGS_PATH),
            "BOUNDARY-RULINGS.md is missing — the rulings the trials cite have no "
            "document to live in")
    text = _read_text(RULINGS_PATH)
    # Prose wraps; the declarations are matched on whitespace-normalized text so
    # a reflowed paragraph is not mistaken for a deleted promise.
    flat = " ".join(text.split())

    require("Append-only" in flat and "frozen the moment it is committed" in flat,
            "BOUNDARY-RULINGS.md no longer declares itself append-only and its "
            "entries frozen on commit — the declaration this law enforces")
    require("does not amend it and cannot" in flat,
            "BOUNDARY-RULINGS.md no longer states its subordination to "
            "BOUNDARY.md — a supplement that may amend the constitution is not a "
            "supplement, and BOUNDARY.md has no amendment mechanism")

    entries = _entries()
    require(len(entries) >= 3,
            "BOUNDARY-RULINGS.md holds %d entries; R1-R3 are cited by the Layer-3 "
            "trials and by this registry" % (len(entries),))
    for i, (entry_id, title) in enumerate(entries, start=1):
        require_equal(entry_id, "R%d" % i,
                      "ruling IDs must run contiguously from R1 in file order "
                      "(append-only: never renumbered, never reused)")
        require(title.strip() != "", "%s has an empty title" % (entry_id,))

    # Every entry declares that it is frozen, and what it holds.
    for entry_id, _title in entries:
        body = _entry_body(text, entry_id)
        require("**Status:** FROZEN on commit." in body,
                "%s does not declare its frozen status" % (entry_id,))
        require("**Holding:**" in body,
                "%s does not state a one-line holding" % (entry_id,))


def _entry_body(text, entry_id):
    """The text of one entry: from its heading to the next entry heading or EOF."""
    starts = [(m.group(1), m.start()) for m in ENTRY_HEADING.finditer(text)]
    for i, (found, pos) in enumerate(starts):
        if found != entry_id:
            continue
        end = starts[i + 1][1] if i + 1 < len(starts) else len(text)
        return text[pos:end]
    raise AssertionError("no entry %s in BOUNDARY-RULINGS.md" % (entry_id,))


# --- 2. append-only, against git history ------------------------------------

def trial_append_only_ledgers_are_append_only_in_git_history():
    if not os.path.isdir(os.path.join(PROJECT_ROOT, ".git")):
        skip("no .git directory — history cannot be checked from a source export")
    code, _out = _git("rev-parse", "--git-dir")
    if code != 0:
        skip("git is unavailable here; the append-only history check needs a clone")

    for name, history_required in LEDGERS:
        path = os.path.join(PROJECT_ROOT, name)
        require(os.path.exists(path), "append-only ledger missing: %s" % (name,))
        current = _read_bytes(path)

        code, out = _git("log", "--format=%H", "--", name)
        require(code == 0, "git log failed for %s" % (name,))
        shas = out.decode("ascii").split()

        if history_required:
            require(len(shas) > 0,
                    "%s has no committed history — the prefix walk below would "
                    "pass vacuously, and this ledger is what proves it does not"
                    % (name,))

        for sha in shas:
            code, blob = _git("show", "%s:%s" % (sha, name))
            require(code == 0, "git show failed for %s at %s" % (name, sha[:12]))
            require(current.startswith(blob),
                    "%s is NOT append-only: the version committed at %s (%d bytes) "
                    "is not a byte-exact prefix of the current file (%d bytes) — "
                    "something already written was rewritten or removed "
                    "(BOUNDARY.md §9.2, CLAUDE.md §5)"
                    % (name, sha[:12], len(blob), len(current)))


# --- 3. every gate a trial applies is authorized ----------------------------

def trial_every_gate_binding_matches_section5_or_a_ruling():
    boundary = _read_text(BOUNDARY_PATH)
    rulings = _read_text(RULINGS_PATH)
    ruling_ids = set(entry_id for entry_id, _title in _entries())
    documents = {"BOUNDARY.md": boundary, "BOUNDARY-RULINGS.md": rulings}

    for rel, const, value, authorities, note in AUTHORIZED_GATES:
        path = os.path.join(TRIALS_DIR, rel)
        require(os.path.exists(path),
                "registry names a trial file that does not exist: %s" % (rel,))
        actual = _module_gate_constants(path).get(const)
        require(actual is not None,
                "%s no longer defines %s — the registry entry authorizing it is "
                "stale, and a gate must not lose its recorded authority silently"
                % (rel, const))
        require_equal(actual, value,
                      "%s::%s drifted from its authorized value (%s)"
                      % (rel, const, note))

        require(len(authorities) > 0,
                "%s::%s claims no authority at all" % (rel, const))
        for doc, clause in authorities:
            if doc == "BOUNDARY-RULINGS.md":
                require(clause in ruling_ids,
                        "%s::%s cites %s, which is not an entry in "
                        "BOUNDARY-RULINGS.md" % (rel, const, clause))
            require(clause in documents[doc],
                    "%s::%s claims authority %r from %s, but that text does not "
                    "occur there — the gate is applied without authority"
                    % (rel, const, clause, doc))


def trial_a_demoted_artifacts_constants_carry_no_companion_ruling():
    """The demotion, machine-checked — `R7` clause 1 in the `R4` clause 1 form.

    A demotion is a change of authority and not of bytes, so what makes it real
    is exactly this registry: the demoted artifact's copies of the §5 clause keep
    the clause and lose the ruling, while the binding artifact's copies carry it.
    An absence records nothing unless something asserts it, and this asserts it —
    a registry edit that handed those rows a ruling back would RE-PROMOTE the
    artifact silently, so it goes red here instead.
    """
    ruling_ids = set(entry_id for entry_id, _title in _entries())
    for rel, entry, why in DEMOTED_DIAGNOSTICS:
        require(entry in ruling_ids,
                "%s is recorded as demoted by %s, which is not an entry in "
                "BOUNDARY-RULINGS.md" % (rel, entry))
        rows = [row for row in AUTHORIZED_GATES if row[0] == rel]
        require(len(rows) > 0,
                "the registry names %s as a demoted diagnostic but authorizes no "
                "constant in it — the demotion has nothing to be about" % (rel,))
        for _rel, const, _value, authorities, _note in rows:
            cited = [clause for doc, clause in authorities
                     if doc == "BOUNDARY-RULINGS.md"]
            require(not cited,
                    "%s::%s cites %s, but that artifact is an UNGATED DIAGNOSTIC "
                    "(%s). A ruling beside a constant is what authorizes a gate "
                    "to bind; restoring one here re-promotes a demoted artifact "
                    "without a ruling that says so"
                    % (rel, const, ", ".join(cited), why))


def trial_the_refused_stock_cannot_acquire_a_layer_7_binding():
    """The refusal, machine-checked — `R8` clause 1's FIFTH SUBSTRATE KILL.

    `R7` clause 1 demoted an artifact, and the check above turns the resulting
    *absence* of a ruling into teeth. `R8` clause 1 refuses a whole stock and
    demotes nothing, so that shape does not fit: no artifact loses an authority
    it had, and there is no absence to assert. The teeth a refusal needs point the
    other way, and this is them — three things together, none of which is a check
    on its own:

      * every registry row bearing a `§5 L7` constant cites `R8`, so the gate is
        applied with the authority that bound it and not with an older one;
      * `R8` itself names `corpora/l7compose` **and** records the whole-stock
        refusal in the same clause, so an entry carrying only half of that cannot
        stand behind the rows;
      * and no such row names a **refused** artifact as the substrate it binds
        on, while every one names the substrate that was bound.

    The third is the one with the mutation behind it. A session that rebound a
    Layer-7 constant to `corpora/murk` — or to any other member of the stock the
    fifth kill refused — would reopen a kill a human ruled on, in a diff that
    changes one string. It goes red here.
    """
    ruling_ids = set(entry_id for entry_id, _title in _entries())
    require(LAYER_7_BINDING_RULING in ruling_ids,
            "%s is not an entry in BOUNDARY-RULINGS.md, so the Layer-7 constants "
            "cite an authority that does not exist"
            % (LAYER_7_BINDING_RULING,))

    rulings = _read_text(RULINGS_PATH)
    entry = _entry_body(rulings, LAYER_7_BINDING_RULING)
    require(LAYER_7_SUBSTRATE in entry,
            "%s must name the artifact it binds" % (LAYER_7_BINDING_RULING,))
    require("85 954" in entry and "refusal to bind" in entry,
            "%s clause 1 binds an artifact AND records the whole-stock refusal "
            "that forced it; an entry carrying only the binding would leave the "
            "fifth substrate kill unrecorded in the document that performed it"
            % (LAYER_7_BINDING_RULING,))

    rows = [row for row in AUTHORIZED_GATES if row[0] == LAYER_7_CONSTANTS_FILE]
    require(len(rows) == 8,
            "the eight §5 L7 constants must all be registered; found %d"
            % (len(rows),))
    for rel, const, _value, authorities, note in rows:
        cited = [clause for doc, clause in authorities
                 if doc == "BOUNDARY-RULINGS.md"]
        require(LAYER_7_BINDING_RULING in cited,
                "%s::%s does not cite %s — the Layer-7 gate binds under that "
                "entry and a constant applying it without one is applied without "
                "authority" % (rel, const, LAYER_7_BINDING_RULING))
        for refused in REFUSED_STOCK:
            require("corpora/%s" % (refused,) not in note,
                    "%s::%s names corpora/%s, which %s clause 1 REFUSED as a "
                    "Layer-7 substrate — the fifth substrate kill, measured "
                    "across 85 954 answerable queries with not one answer absent "
                    "from its own stream. Binding a Layer-7 gate there reopens a "
                    "kill a human ruled on"
                    % (rel, const, refused, LAYER_7_BINDING_RULING))
        require(LAYER_7_SUBSTRATE in note,
                "%s::%s does not name %s as the substrate it is bound to, so "
                "the row applies a gate this entry bound to an artifact without "
                "recording which one" % (rel, const, LAYER_7_SUBSTRATE))


def trial_no_layer_8_clause_cites_auroc():
    """`R9` clause 3's REFUSAL, machine-checked — the third shape of teeth.

    `R7` clause 1 DEMOTED an artifact and the registry recorded it by the
    **absence** of a ruling beside that artifact's constants; `R8` clause 1
    REFUSED a whole stock and the registry recorded it by the **converse**, since
    a refusal leaves no absence to assert. `R9` clause 3 refuses neither an
    artifact nor a stock but a **clause of a gate** — the calibration cell of
    Layer 8's seven — and that needs a third shape again: what must go red is the
    later diff that quietly gives the refused cell a number.

    So three things together, none of which is a check on its own:

      * every Layer-8 registry row cites `R9`, and no Layer-8 row declares a
        calibration constant — `AUROC`, `Brier` or `ECE` — because `R9` clause 3
        forbids a Layer-8 clause to cite `AUROC` at all and leaves `ECE`
        **reported and ungated** over `§3.4`'s own denominator (`R8` clause 6);
      * the Layer-8 constants file declares no such constant either, so the
        refusal cannot be reopened by a constant nobody registered — the
        completeness check would find it, and this says what finding it means;
      * and `R9` itself records the refusal's ground, so an entry that kept the
        binding and dropped the refusal cannot stand behind the rows.

    The reason `n/a` is a failure here and not a gap is `R7` clause 3(a)'s
    instrument-range ground, applied and not narrowed: a gate is an instrument
    and declines to certify what it cannot measure. What Layer 8 adds is that the
    domain cannot be repaired by any artifact of the shape the Phase 3->4 gate
    document defines — a correct describer never answers where it would be wrong,
    so `n_neg = 0` for the witness and for the oracle alike, and a non-empty
    negative class is a property of a bad engine.
    """
    ruling_ids = set(entry_id for entry_id, _title in _entries())
    require(LAYER_8_BINDING_RULING in ruling_ids,
            "%s is not an entry in BOUNDARY-RULINGS.md, so the Layer-8 constants "
            "cite an authority that does not exist"
            % (LAYER_8_BINDING_RULING,))

    entry = _entry_body(_read_text(RULINGS_PATH), LAYER_8_BINDING_RULING)
    require(LAYER_8_SUBSTRATE in entry,
            "%s must name the artifact it binds" % (LAYER_8_BINDING_RULING,))
    require("may not cite `AUROC`" in entry,
            "%s no longer records the refusal of the calibration cell. An entry "
            "that kept the binding and dropped the refusal would leave six "
            "ratified numbers standing on a clause of law that had quietly lost "
            "its hardest half" % (LAYER_8_BINDING_RULING,))

    rows = [row for row in AUTHORIZED_GATES if row[0] == LAYER_8_CONSTANTS_FILE]
    require(len(rows) == 6,
            "R9 clause 2 ratifies SIX of Layer 8's seven threshold cells and the "
            "seventh is refused; the registry carries %d Layer-8 rows"
            % (len(rows),))
    for rel, const, _value, authorities, note in rows:
        cited = [clause for doc, clause in authorities
                 if doc == "BOUNDARY-RULINGS.md"]
        require(LAYER_8_BINDING_RULING in cited,
                "%s::%s does not cite %s — §5 states no Layer-8 threshold at all, "
                "so that entry is the whole of this constant's authority"
                % (rel, const, LAYER_8_BINDING_RULING))
        require("R9 clause" in note,
                "%s::%s does not name the clause of %s it is ratified by. A "
                "Layer-8 row's authority is one entry and nothing else, so the "
                "clause is the only thing that says WHICH holding it applies"
                % (rel, const, LAYER_8_BINDING_RULING))

    declared = _module_gate_constants(os.path.join(TRIALS_DIR,
                                                   LAYER_8_CONSTANTS_FILE))
    for const in sorted(declared):
        for forbidden in REFUSED_LAYER_8_QUANTITIES:
            require(forbidden not in const,
                    "%s::%s names %s. R9 clause 3 REFUSES Layer 8's calibration "
                    "cell and forbids a Layer-8 clause to cite AUROC: at Layer 8 "
                    "a non-empty negative class is a property of a bad engine and "
                    "never of the artifact, so R7 clause 3(b)'s domain guarantee "
                    "cannot be a theorem an artifact carries and R7 clause 3(a)'s "
                    "n/a DISQUALIFIES. A constant here reopens a refusal a human "
                    "ruled on" % (LAYER_8_CONSTANTS_FILE, const, forbidden))


def trial_no_layer_9_clause_cites_novelty():
    """`R10` clause 4's forbidden clause SHAPE — the fourth shape of teeth.

    `R7` clause 1 demoted an **artifact** and the registry records it by an
    absence; `R8` clause 1 refused a whole **stock** and records it by the
    converse; `R9` clause 3 refused a **clause of a gate** and records it by the
    refused cell acquiring no constant. `R10` refuses **nothing** — it is the
    first of the last four Stage As to measure every cell it was handed — so the
    thing that needs teeth here is different again: it forbids a clause
    **shape**, and what must go red is the later diff that states a Layer-9
    clause in the shape a human ruled out.

    Four things together, none of which is a check on its own:

      * every Layer-9 registry row cites `R10`, and cites it **alone** — `§5`
        states no Layer-9 threshold at all, so a row pairing one with a `§5`
        clause would be citing a clause that does not exist, which is `R9`
        clause 2's finding one layer on;
      * every Layer-9 row names the **clause** of `R10` it is ratified by, since
        a Layer-9 row's whole authority is one entry and the clause is the only
        thing that says *which* holding it applies;
      * no Layer-9 row and no constant in the Layer-9 constants file names
        **novelty** — `R10` clause 4 forbids a Layer-9 clause to cite it in `§5
        L7`'s byte-comparison-against-the-store form, because a successor's
        specification is *about* the predecessor's store and its bytes may
        lawfully coincide with it;
      * and `R10` itself still records the binding **and** the constraint, so an
        entry that kept the numbers and dropped either cannot stand behind the
        rows.

    `R9` is deliberately **not** required on any row and its absence is the
    point: `R10` carries `R9` clauses 4, 5 and 6 by **reasoning and not by
    authority**, which `R9` clause 7 requires to be said out loud, so a row that
    cited `R9` would be borrowing an authority the entry declined to borrow.
    """
    ruling_ids = set(entry_id for entry_id, _title in _entries())
    require(LAYER_9_BINDING_RULING in ruling_ids,
            "%s is not an entry in BOUNDARY-RULINGS.md, so the Layer-9 constants "
            "cite an authority that does not exist"
            % (LAYER_9_BINDING_RULING,))

    entry = _entry_body(_read_text(RULINGS_PATH), LAYER_9_BINDING_RULING)
    # Prose wraps; the sentences below are matched on whitespace-normalized text
    # so a reflowed paragraph is not mistaken for a deleted holding — the form
    # `trial_boundary_rulings_exists_and_is_well_formed` established above.
    flat = " ".join(entry.split())
    require(LAYER_9_SUBSTRATE in flat,
            "%s must name the artifact it binds" % (LAYER_9_BINDING_RULING,))
    require("may **not** cite novelty" in flat,
            "%s no longer records the forbidden clause shape. An entry that kept "
            "five ratified numbers and dropped the constraint carrying "
            "the Phase 3->4 gate document's §5.3 and R9 clause 5 forward would leave "
            "the "
            "constraint in prose nobody enforces" % (LAYER_9_BINDING_RULING,))
    require("ONE CLAUSE WIDE" in flat,
            "%s no longer records that the gate is one clause wide. Four of the "
            "five cells are identities any functioning Layer-1 engine attains "
            "for free, so R2 obligation 2 rests on emission groundedness ALONE — "
            "an entry that dropped that sentence would be five numbers with the "
            "reason they discriminate removed" % (LAYER_9_BINDING_RULING,))

    rows = [row for row in AUTHORIZED_GATES if row[0] == LAYER_9_CONSTANTS_FILE]
    require(len(rows) == 6,
            "R10 clause 2 ratifies all FIVE of Layer 9's cells and none is "
            "refused, in SIX rows because §2.3's lineage/promotion cell states "
            "two numbers; the registry carries %d Layer-9 rows" % (len(rows),))
    for rel, const, _value, authorities, note in rows:
        cited = [clause for doc, clause in authorities
                 if doc == "BOUNDARY-RULINGS.md"]
        require_equal(cited, [LAYER_9_BINDING_RULING],
                      "%s::%s cites %r. A Layer-9 row cites %s and nothing else: "
                      "§5 states no Layer-9 threshold for one to pair with, and "
                      "R10 carries R9's reasoning without its authority"
                      % (rel, const, cited, LAYER_9_BINDING_RULING))
        require("R10 clause" in note,
                "%s::%s does not name the clause of %s it is ratified by"
                % (rel, const, LAYER_9_BINDING_RULING))
        for forbidden in FORBIDDEN_LAYER_9_CLAUSE_SHAPES:
            require(forbidden not in const.upper(),
                    "%s::%s names %s. R10 clause 4 forbids a Layer-9 clause to "
                    "cite novelty in §5 L7's byte-comparison-against-the-store "
                    "form: a successor's specification is ABOUT the "
                    "predecessor's store, so its bytes may lawfully coincide "
                    "with it and an engine penalized for that coincidence is "
                    "penalized for being right"
                    % (rel, const, forbidden))

    declared = _module_gate_constants(os.path.join(TRIALS_DIR,
                                                   LAYER_9_CONSTANTS_FILE))
    for const in sorted(declared):
        for forbidden in FORBIDDEN_LAYER_9_CLAUSE_SHAPES:
            require(forbidden not in const.upper(),
                    "%s::%s names %s. R10 clause 4 forbids the shape, and a "
                    "constant nobody registered would be the quiet way to state "
                    "a clause in it" % (LAYER_9_CONSTANTS_FILE, const, forbidden))


def trial_the_r11_remedies_stay_applied_and_r11_declares_no_gate():
    """`R11`'s holding, machine-checked — the FIFTH shape of teeth.

    The four shapes before this one all guard something a later diff could
    *add*: a rebound substrate, a refused artifact acquiring an authority, a
    refused cell acquiring a number, a forbidden clause shape acquiring a
    constant. `R11` guards the opposite — two remedies that are already applied
    to the tree, and whose failure mode is a later diff that quietly takes one
    back and reopens a freeze a human unblocked.

    Four things are checked together and none is a check on its own:

      * the entry **exists**, so the remedies applied at its authority still have
        one. Deleting `R11` goes red here, and separately on the append-only
        prefix walk once the entry has a committed version;
      * each holding **occurs verbatim in the entry**, so a remedy cannot be left
        standing in the tree with the sentence that authorized it gone;
      * each remedy's **enforcing trial exists, by name, in the file the row
        names** — read by `ast` and never imported, like every other check in
        this file. A holding whose enforcement was renamed away would otherwise
        pass silently, which is the exact failure the registry exists to catch;
      * and **no registry row cites `R11`**, because `R11` ratifies no threshold
        and no ceiling. A gate registered against it would be a number applied
        under an entry that declares none.

    Clause 3's three refusals and clause 6's scope are required in the entry's
    own text for the same reason the clauses state them there: an entry that lost
    *"No `v2` is cut here"* is an entry a later session could read as authorizing
    the cut this one deliberately did not take.
    """
    ruling_ids = set(entry_id for entry_id, _title in _entries())
    require(R11_ENTRY in ruling_ids,
            "%s is not an entry in BOUNDARY-RULINGS.md. The checksum-in-summary "
            "policy and the pinned v1 reference are applied to this tree under "
            "its authority, and an applied remedy whose ruling has been deleted "
            "is a change nobody authorized" % (R11_ENTRY,))

    entry = _entry_body(_read_text(RULINGS_PATH), R11_ENTRY)
    flat = " ".join(entry.split())

    for clause, holding, rel, trial_name in R11_REMEDIES:
        require(" ".join(holding.split()) in flat,
                "%s %s no longer states its holding (%r) — the remedy is applied "
                "in %s and the sentence authorizing it is gone"
                % (R11_ENTRY, clause, holding, rel))
        path = os.path.join(TRIALS_DIR, rel)
        require(os.path.exists(path),
                "%s %s names %s as where its remedy is enforced, and that file "
                "does not exist" % (R11_ENTRY, clause, rel))
        tree = ast.parse(_read_bytes(path), filename=path)
        names = set(node.name for node in tree.body
                    if isinstance(node, ast.FunctionDef))
        require(trial_name in names,
                "%s::%s does not exist, so %s %s's remedy is applied to the tree "
                "and checked by nothing. A renamed trial is how an enforced "
                "holding becomes an unenforced one without a diff that says so"
                % (rel, trial_name, R11_ENTRY, clause))

    for refusal in R11_REFUSALS:
        require(refusal in flat,
                "%s clause 3 no longer carries the refusal %r in its own text. "
                "All three shortcuts the evidence document refused stay refused, "
                "and the clause states them here rather than citing them because "
                "the road not taken is part of what the ruling holds"
                % (R11_ENTRY, refusal))

    for sentence in R11_SCOPE:
        require(" ".join(sentence.split()) in flat,
                "%s clause 6 no longer states %r. The entry UNBLOCKS the v2 "
                "freeze and does not EXECUTE it; an entry that lost its scope "
                "sentence is one a later session could read as authorizing the "
                "cut it deliberately did not take" % (R11_ENTRY, sentence))

    for rel, const, _value, authorities, _note in AUTHORIZED_GATES:
        cited = [clause for doc, clause in authorities
                 if doc == "BOUNDARY-RULINGS.md"]
        require(R11_ENTRY not in cited,
                "%s::%s cites %s. That entry ratifies NO threshold and NO "
                "ceiling — R2 is the only other entry that authorizes none — so "
                "a gate "
                "registered against it would be a number applied under an entry "
                "that never stated one" % (rel, const, R11_ENTRY))


def trial_no_trial_applies_an_undeclared_gate():
    """Completeness: no `GATE_*` / `CEILING_*` constant escapes the registry.

    Without this, the registry would authorize only what it already knows about
    and a new unauthorized gate could simply not be listed. With it, declaring a
    gate constant is what makes it discoverable, so the only way to add a gate is
    to give it an authority.
    """
    declared = set((rel, const) for rel, const, _v, _a, _n in AUTHORIZED_GATES)
    undeclared = []
    for path in _all_trial_files():
        rel = os.path.relpath(path, TRIALS_DIR).replace(os.sep, "/")
        for const, value in sorted(_module_gate_constants(path).items()):
            if (rel, const) not in declared:
                undeclared.append("%s::%s = %d" % (rel, const, value))
    require(not undeclared,
            "these gate constants are applied by trials but authorized by "
            "nothing — add each to AUTHORIZED_GATES with its §5 clause or its "
            "BOUNDARY-RULINGS.md entry: %s" % ", ".join(undeclared))
