"""laws/ — `BOUNDARY-HIGH.md`: the structural law for Layers 8 and 9, and its
NO-NUMBER property, enforced mechanically.

`BOUNDARY.md §5` defers the Layer-8 and Layer-9 thresholds to a document written
at the Phase 3→4 gate, and `BOUNDARY-RULINGS.md`'s preamble names it — *"call it
`BOUNDARY-HIGH.md`"*. `[L7] [ASCEND-SPEC]` wrote it. It settles the measures,
the substrate doctrine, the humility construction, two law seams and the
schedule, and **declares no threshold at all**: `R2` binds it in its own text
(*"at every layer, including `BOUNDARY-HIGH.md` when it is written"*) and
requires a gate's discrimination arithmetic recorded **before** the gate binds,
so a number written there — with no artifact, no measure and no baseline behind
it — would be the discrimination failure `R2` exists to forbid, committed in the
act of scheduling the gate.

This is a **laws** trial and not an `ops` one for the reason `t_rulings.py` gives
for itself (§6): what it guards is *legality*, not capability. A threshold
applied without authority is an illegal threshold whatever an engine scores
against it, and a canon-grade document that stopped being append-only would break
the discipline every layer above it will rest on.

Four things are checked.

## 1. The document exists and is well-formed

Its status block, its subordination to `BOUNDARY.md` (a supplement that could
amend the constitution is not a supplement, and `BOUNDARY.md` has no amendment
mechanism), its append-only declaration — which is what check 3 enforces — and
the sections its own schedule refers to.

## 2. The committed hash is pinned

`SPEC_SHA256` is the file's hash at the commit that froze it. A change to the
document is **red unless the same commit changes the pin**, which is exactly the
point: `§6.2` there says an amendment is a later ruling's job, and a pin that can
only move in a commit carrying that ruling is what makes an amendment visible
rather than quiet.

## 3. Append-only, against git history

The same walk `t_rulings.py` runs over `BOUNDARY.log` and `BOUNDARY-RULINGS.md`:
every committed version of the file must be a **byte-exact prefix** of the file
on disk now. It is vacuous exactly once — on the commit that creates the file —
exactly as `BOUNDARY-RULINGS.md`'s was, and the two checks together give the
document its discipline: **appends only, and each append re-pins the hash under a
ruling.**

Skips only when git itself is unavailable (a source export rather than a clone) —
never when the answer would be inconvenient.

## 4. The NO-NUMBER property

`BOUNDARY-HIGH.md §0` states it as a property that can be checked rather than
trusted, and this is the check. Two halves:

  * **in the document** — every cell of every `threshold` column reads exactly
    `DEFERRED — Stage A + ruling` and carries **no digit**. The document is free
    to *cite* ratified numbers in its prose (`§5 L7`'s `F ≥ 950`, `R7` clause
    3(c)'s window) because citing is not declaring; what it may not do is put a
    number where a gate constant would live, and the threshold column is exactly
    that place;
  * **in the repository** — no Layer-8 or Layer-9 trial directory, engine file or
    adapter exists (`R2`'s standing step orders them after Stage A's arithmetic),
    and no gate constant cites this document or `§5`'s deferral cell as its
    authority. `t_rulings.py`'s registry is where a gate acquires an authority;
    a Layer-8 row appearing there before a ruling exists is a threshold that
    skipped the arithmetic.

The second half is the one with the mutation behind it: a session that wrote a
number into a threshold cell, or a `GATE_*` constant into a Layer-8 trial, would
turn a deferral into an authority in a diff that changes one token.

**One operational note, recorded because it cost this session a false red.**
Re-pinning replaces a 64-character hex with another, so a mutated copy of this
file has **exactly the same size** as the restored one; `run.py` loads trial
modules by path, and CPython will serve a cached `__pycache__/*.pyc` when size
and mtime-seconds both match. A mutation run that re-pins and restores inside one
second can therefore leave a stale bytecode cache that reports the mutated
constant against the restored file. It is a property of the loader and not of
this check — clear `__pycache__` after a mutation run, and read the red as *"the
pin the interpreter loaded"* rather than *"the pin in the file"*.

**This trial is written to be ADVANCED and not weakened.** When Layer 8's Stage A
runs, `trials/ascension/l8/` will exist and its absence assertion moves to a
presence assertion under a dated note, in the form `l6/t_attainability_b.py` and
`l7/t_attainability.py` each took three times — an inventory of where `R2`'s
order has got to, never a claim that is quietly dropped.
"""

import hashlib
import os
import re
import subprocess

from _harness import PROJECT_ROOT, require, require_equal, skip

SPEC_NAME = "BOUNDARY-HIGH.md"
SPEC_PATH = os.path.join(PROJECT_ROOT, SPEC_NAME)
RULINGS_REGISTRY = os.path.join(PROJECT_ROOT, "trials", "laws", "t_rulings.py")

# The hash of the document at the commit that froze it. It moves only in a commit
# that also carries the ruling authorizing the change (BOUNDARY-HIGH.md §6.2).
#
# Note added 2026-08-08 ([L7] [RULING] R9 recorded). THE PIN MOVES FOR THE FIRST
# TIME, and it moves in the commit that appends BOUNDARY-RULINGS.md R9, which is
# exactly what §6.2 says the pin is for: "the pin can only change in a commit
# that also carries the ruling authorizing the change". What changed is an
# APPEND at the end of the document -- a dated note recording where §2.1's
# CALIBRATION row stops holding, R9 clause 3 having refused that cell and
# forbidden any Layer-8 clause to cite AUROC. The append-only prefix walk below
# is what forced the note to the end rather than beneath §2.1: a note inserted
# mid-file would break the property the note exists to honour, and the note says
# so in its own text. NOTHING ELSE IN THE DOCUMENT MOVED -- no threshold cell,
# no table row, no section -- and check 4 below is unchanged and still green,
# which is the property that matters most on a ratification: the deferral
# survives its own discharge.
#
# Note added 2026-08-09 ([L8] [RULING] R10 recorded). THE PIN MOVES A SECOND AND
# LAST TIME, in the commit that appends BOUNDARY-RULINGS.md R10 -- again exactly
# what §6.2 says the pin is for. What changed is again an APPEND at the end of
# the document: a dated note recording where §2.4 clause 4's "no Layer-8 or
# Layer-9 gate binds on anything" stops holding for its remaining half, and where
# §2.3's five deferred cells are discharged. R10 clause 1 binds both sides of the
# Layer-9 gate on corpora/l9birth with its declared configuration, and clause 2
# ratifies all five cells and refuses none. NOTHING ELSE IN THE DOCUMENT MOVED --
# no threshold cell, no table row, no section -- and check 4 below is unchanged
# and still green ON THE SESSION THAT RATIFIED THE LAST FIVE CELLS IT DEFERS,
# which is the strongest form of the property this pin exists to make visible.
# §2.3's conformance row is NOT amended: R10 clause 7 declines to presume it and
# no directive asked for it, so the note records the reading and leaves the row.
SPEC_SHA256 = "113e87b5b776f0039da2b24524d9b6f21ec0abf0fe2590ea17116f40431941fd"

# The one string a threshold cell may carry. No digit, by construction.
DEFERRAL_TOKEN = "DEFERRED — Stage A + ruling"

# The measure tables of §2: Layer 8's rows and Layer 9's rows. A document that
# lost its tables would satisfy "no cell carries a digit" vacuously, so the count
# is asserted too — not as a gate on the document's shape, but so the check
# cannot pass by having nothing left to check.
MIN_DEFERRED_CLAUSES = 12

# Sections the document's own schedule refers to. Named here so a section that
# disappeared would be caught by the document's own index rather than by a reader.
REQUIRED_SECTIONS = (
    "## §0. The ordering collision, and the resolution",
    "## §1. What binds at Layers 8 and 9 regardless of any threshold",
    "## §2. The measures, before the thresholds",
    "## §3. The substrate doctrine — what a Layer-8 artifact IS",
    "## §4. The humility axes",
    "## §5. The law seams",
    "## §6. The schedule",
    "## §7. What this document does not do",
    "## §8. Where this document is checked",
)

# The rulings that bind this document sight-unseen (BOUNDARY.log line 48): six
# holdings across these five entries — R2, R4 clause 5, R5 clauses 1-4, R7
# clause 3, R7 clauses 4-5, R8 clause 3. It acknowledges each by name; a document
# that dropped one would be applying a discipline it no longer says it is under.
BINDING_RULINGS = ("R2", "R4", "R5", "R7", "R8")

# R2's standing step orders every one of these after Stage A's arithmetic, and
# Stage A has not run. Each is an inventory line, advanced when the order does.
LAYER_8_9_ABSENT = (
    "trials/strain/l9",
    "trials/adapters/l9.py",
)

# Note added 2026-08-09 ([L8] [PULSE] post-L8 survey). THE INVENTORY GAINS A
# CATEGORY IT COULD NOT EXPRESS, and the earlier tuples are left exactly as they
# were rather than merged, so the record still says which step put each path
# where. `trials/ascension/l9` moves OUT of the absence tuple above and into the
# tuple below, because this PULSE deposited `trials/ascension/l9/PRE-READ.md` —
# the fourth in the series the [L4], [L5] and [L6] PULSEs deposited at
# ascension/l5 (in the log), ascension/l6/ and ascension/l7/.
#
# WHY THE ABSENCE ASSERTION DID NOT REACH IT, in its own words: it says "R2's
# standing step orders TRIALS AND ENGINE after the attainability arithmetic",
# and a pre-read is NEITHER. It binds nothing, names no corpus, applies no gate,
# declares no constant, and leaves laws/t_rulings.py untouched. What the
# inventory could not express is the category the file is in, and a category it
# cannot express is one a session would have to either work around or delete.
#
# AND THE REPLACEMENT IS STRICTER THAN THE ABSENCE IT REPLACES, which is what
# makes this an advance and not a relaxation: a bare absence asserted "no
# Layer-9 work exists"; the check below asserts that the only Layer-9 artifact is
# a document that binds nothing AND enumerates what that directory may not
# contain — no t_*.py (so run.py walks it and finds nothing), no GATE_*/CEILING_*
# constant, no ATTAINABILITY.md, no adapter, no engine. EVERY OTHER LAYER-9 PATH
# STAYS ABSENT above, `core/layers/l9_*` stays swept, and the no-number property
# of BOUNDARY-HIGH.md is untouched and green.
LAYER_9_PRE_READ_DIR = "trials/ascension/l9"
LAYER_9_PRE_READ_ALLOWED = ("PRE-READ.md",)

# Note added 2026-08-08 ([L7] [ASCEND] layer-8 stage A). THE INVENTORY IS
# ADVANCED BY EXACTLY ONE STEP, in the form this trial's own docstring asks for
# ("when Stage A runs, `trials/ascension/l8/` will exist and its absence
# assertion moves to a presence assertion under a dated note, in the form
# `l6/t_attainability_b.py` and `l7/t_attainability.py` each took three times —
# an inventory of where R2's order has got to, never a claim that is quietly
# dropped"). Two paths move from the absence tuple to the presence tuple below:
# `trials/ascension/l8` and `trials/ops/l8`, which are what BOUNDARY-HIGH.md
# §6.1's Stage-A row authorizes and nothing else. TEN PATHS STAY ABSENT and are
# the ones §6.1 puts at Stage B and later — humility/l8 with its mandatory
# IMPOSSIBILITY.md, inheritance/l8, strain/l8, the adapter, and every Layer-9
# path — so a session that wrote a battery before the ruling still goes red
# here. The two halves the no-number property rests on are UNCHANGED: no
# core/layers/l8_* or l9_* engine file exists, and no gate constant anywhere
# under trials/ cites this document or §5's deferral cell as its authority.
LAYER_8_9_PRESENT_SINCE_STAGE_A = (
    "trials/ascension/l8", "trials/ops/l8",
)

# Note added 2026-08-08 ([L7] [ASCEND] layer-8 stage B). THE INVENTORY IS
# ADVANCED BY EXACTLY ONE STEP AGAIN, and the Stage-A tuple above is left as it
# was rather than extended, so the record says WHICH step put each path there.
# BOUNDARY-HIGH.md §6.1's Stage-B row authorizes exactly these two -- "the
# batteries frozen engine-gated: ascension, humility/l8 with its mandatory
# IMPOSSIBILITY.md, inheritance/l8, and the standing checkpoint: humility green
# + ascension skipped" -- and nothing else, so `trials/strain/l8` (Stage D), the
# adapter (Stage C) and every Layer-9 path STAY ABSENT below. The two halves the
# no-number property rests on are UNCHANGED: no core/layers/l8_* or l9_* engine
# file exists, and no gate constant anywhere under trials/ cites this document
# or §5's deferral cell as its authority -- R9 clause 2's six numbers cite the
# RULING, which is where BOUNDARY-HIGH.md §6.2 puts every deferred number and
# says in its own text is not this document.
LAYER_8_PRESENT_SINCE_STAGE_B = (
    "trials/humility/l8", "trials/inheritance/l8",
)

# Note added 2026-08-09 ([L7] [ASCEND] layer-8 stages C+D+E). THE INVENTORY IS
# ADVANCED BY ITS LAST STEP FOR THIS LAYER, and the two earlier tuples are left
# exactly as they were rather than merged, so the record still says WHICH step
# put each path there. BOUNDARY-HIGH.md §6.1's Stage-C/D rows authorize exactly
# these two — the ENGINE and its adapter at Stage C, and §6's strain class at
# Stage D — and the ENGINE FILE moves with them, which is why the core/layers
# sweep below now forbids `l9_` alone. Everything Layer 9 is STAYS ABSENT: its
# ascension, humility, inheritance, ops and strain directories, its adapter and
# its engine, because R9 clause 7 records in its own text that a Layer-8 ruling
# does not reach that layer and BOUNDARY-HIGH.md §2.4 clause 2 puts each of its
# five deferred cells at its own Stage A.
#
# THE NO-NUMBER PROPERTY IS UNCHANGED AND IS THE POINT: every threshold cell of
# BOUNDARY-HIGH.md still reads the deferral token and carries no digit, on the
# session that CLAIMED the layer those cells defer. The six Layer-8 numbers cite
# R9, which is where §6.2 puts every deferred number and says in its own text is
# not this document.
LAYER_8_PRESENT_SINCE_STAGE_C = (
    "trials/strain/l8", "trials/adapters/l8.py",
    "core/layers/l8_self_description.py",
)

# Note added 2026-08-09 ([L8] [ASCEND] layer-9 stage A). THE INVENTORY IS
# ADVANCED BY EXACTLY ONE STEP, for the LAST layer there is, and every earlier
# tuple is left exactly as it was rather than merged — so the record still says
# WHICH step put each path where. `trials/ops/l9` moves out of the absence tuple
# above and `trials/ascension/l9` out of the pre-read regime below, because
# BOUNDARY-HIGH.md §6.1's Stage-A row authorizes exactly those two — *"builds
# and freezes the artifact (§3); computes the arithmetic … records it in
# trials/ascension/l9/ATTAINABILITY.md with a drift trial; DRAFTS the ruling and
# does not append it"* — and nothing else.
#
# FIVE LAYER-9 PATHS STAY ABSENT and they are the ones §6.1 puts at Stage B and
# later: humility/l9 with its mandatory IMPOSSIBILITY.md, inheritance/l9,
# strain/l9, the adapter, and the engine — `core/layers/l9_*` stays swept below.
# A session that wrote a battery before the ruling still goes red here, which is
# R2's standing step made structural: attainability arithmetic -> trials ->
# engine.
#
# AND THE PRE-READ REGIME IS SUCCEEDED RATHER THAN RELAXED. What replaced the
# bare absence at [L8] [PULSE] was an enumeration of what a pre-read may not
# contain; what replaces it now is an enumeration of what a STAGE A may contain
# — the pre-read, the arithmetic, the drift trial and the ruling draft, and
# nothing else. The two properties that mattered are unchanged and are asserted
# for the same reason: no `GATE_*` / `CEILING_*` constant is declared anywhere
# in that directory (`ascension/l9/t_attainability.py` asserts it of the ops
# directory and the three shared modules too), and no Layer-9 row exists in
# `laws/t_rulings.py`'s registry. The no-number property of BOUNDARY-HIGH.md is
# untouched and green: its five Layer-9 threshold cells still read the deferral
# token and carry no digit, on the session that MEASURED them.
LAYER_9_PRESENT_SINCE_STAGE_A = (
    "trials/ascension/l9", "trials/ops/l9",
)
LAYER_9_STAGE_A_ALLOWED = (
    "PRE-READ.md", "ATTAINABILITY.md", "RULING-R10-DRAFT.md",
    "t_attainability.py",
)

# Note added 2026-08-09 ([L8] [ASCEND] layer-9 stage B). THE INVENTORY IS
# ADVANCED BY EXACTLY ONE STEP, FOR THE LAST TIME — §5's ladder has nine rows and
# BOUNDARY-HIGH.md §6.1's schedule ends with Layer 9's own arc, so after this
# there is no further Stage B for any layer. Every earlier tuple is left exactly
# as it was rather than merged, so the record still says WHICH step put each path
# where.
#
# TWO PATHS MOVE out of the absence tuple above: `trials/humility/l9` and
# `trials/inheritance/l9`, which are what BOUNDARY-HIGH.md §6.1's Stage-B row
# authorizes and nothing else — *"the batteries frozen engine-gated — ascension,
# humility/l9 with its mandatory IMPOSSIBILITY.md, inheritance/l9 — and the
# standing checkpoint: humility green + ascension skipped"*. `trials/strain/l9`
# (Stage D), the adapter (Stage C) and the engine STAY ABSENT, and
# `core/layers/l9_*` stays swept below, so a session that wrote a strain or an
# engine before its stage still goes red here.
#
# AND THE STAGE-A ALLOWANCE IS SUCCEEDED RATHER THAN RELAXED, in the form the
# pre-read regime was succeeded at Stage A. What the earlier tuple allowed
# `trials/ascension/l9` to hold was the pre-read, the arithmetic, its drift trial
# and the ruling draft; what the tuple below allows is that plus EXACTLY the two
# artifacts a Stage B produces there — the battery and the Stage-B record. The
# earlier tuple stays as the record of what that directory was allowed to hold
# before Stage B ran, and the two properties that mattered are unchanged and
# asserted for the same reason: no `GATE_*` / `CEILING_*` constant is declared
# anywhere in that directory (`ascension/l9/t_attainability.py` asserts it of the
# ops directory and of `_l9derive.py` / `_l9build.py` too, and
# `ops/l9/t_stage_b.py` asserts the batteries IMPORT theirs), and every Layer-9
# gate constant cites R10 alone.
#
# THE NO-NUMBER PROPERTY IS UNCHANGED AND IS THE POINT: every threshold cell of
# BOUNDARY-HIGH.md still reads the deferral token and carries no digit, and its
# pinned hash is untouched — this session appends nothing to that document and
# drafts NO R11 (trials/ascension/l9/STAGE-B.md §7).
LAYER_9_PRESENT_SINCE_STAGE_B = (
    "trials/humility/l9", "trials/inheritance/l9",
)
LAYER_9_STAGE_B_ALLOWED = LAYER_9_STAGE_A_ALLOWED + ("STAGE-B.md", "t_birth.py")

# Note added 2026-08-10 ([L9] [ASCEND] layer-9 stages C+D+E). THE INVENTORY IS
# ADVANCED BY ITS LAST STEP, FOR THE LAST LAYER THERE IS — `§5`'s ladder has nine
# rows and BOUNDARY-HIGH.md `§6.1`'s schedule ends with Layer 9's own arc, so
# after this there is no further stage for any layer and this tuple is the end of
# the record. Every earlier tuple is left exactly as it was rather than merged, so
# it still says WHICH step put each path where.
#
# THE ABSENCE TUPLE EMPTIES. `LAYER_8_9_ABSENT` above held the two remaining
# Layer-9 paths — `trials/strain/l9` (Stage D) and `trials/adapters/l9.py`
# (Stage C) — and BOUNDARY-HIGH.md `§6.1`'s Stage-C and Stage-D rows authorize
# exactly those two, with the ENGINE moving alongside them. It is left in place
# with its own note rather than deleted, because a tuple that vanished would take
# the record of what it once forbade with it; what changes is that
# `LAYER_9_ABSENT_UNTIL_STAGE_C` below now carries those paths as PRESENCES and
# the absence loop is asserted over what remains, which is nothing. An empty
# absence assertion is not a weakening here and could not be one anywhere else:
# `§5` has no tenth row for a later session to skip ahead to.
#
# AND THE `core/layers` SWEEP STOPS, which is the one line in this file that had
# to change rather than grow. It forbade `l9_` — *"a Layer-9 engine before its
# gate has an attainability arithmetic, which is the ordering R2 exists to
# forbid"* — and that ordering was kept: the arithmetic ran at Stage A
# (`BOUNDARY.log` line 57), `R10` was appended by a human (line 58), the
# batteries were frozen engine-gated at Stage B (line 59), and only then was
# `core/layers/l9_birth.py` written. The sweep is replaced by a PRESENCE
# assertion on that file, so what the line now says is *the engine exists and was
# built in R2's order* rather than *no engine exists yet* — advanced, never
# dropped.
#
# THE NO-NUMBER PROPERTY IS UNCHANGED AND IS THE POINT, for the last time: every
# threshold cell of BOUNDARY-HIGH.md still reads the deferral token and carries no
# digit, ON THE SESSION THAT CLAIMED THE LAYER THOSE CELLS DEFER. The six Layer-9
# numbers cite `R10`, which is where `§6.2` puts every deferred number and says in
# its own text is not this document; this session appends nothing to it, moves its
# pin not at all, and drafts no `R11`.
LAYER_9_PRESENT_SINCE_STAGE_C = (
    "trials/strain/l9", "trials/adapters/l9.py",
    "core/layers/l9_birth.py",
)

# §6 requires an `IMPOSSIBILITY.md` of EVERY humility trial, and
# BOUNDARY-HIGH.md §4.2 makes the Layer-9 one carry a further duty: it says which
# of the named kinds applies or that it is a new one, and a new one is named at
# this layer's own Stage B, FROM MEASUREMENT, by the document that measures it.
# R10 clause 7 reserves exactly that and records that the ruling does not mint it.
MANDATORY_IMPOSSIBILITY = (
    "trials/humility/l8/IMPOSSIBILITY.md",
    "trials/humility/l9/IMPOSSIBILITY.md",
)


# --- helpers ----------------------------------------------------------------

def _read_bytes(path):
    with open(path, "rb") as fh:
        return fh.read()


def _spec_text():
    return _read_bytes(SPEC_PATH).decode("utf-8")


def _git(*args):
    proc = subprocess.run(("git",) + args, cwd=PROJECT_ROOT,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.returncode, proc.stdout


def _table_rows(text):
    """Yield (line_number, cells) for every markdown table row in the document."""
    for number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped.startswith("|") or not stripped.endswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        yield number, cells


def _is_separator(cells):
    return all(set(cell) <= set("-: ") and cell for cell in cells)


def _threshold_cells(text):
    """Every cell under a column headed `threshold`, with its line number.

    The header row fixes the column index; the rows that follow are read at that
    index until a line that is not a table row. Separator rows are skipped.
    """
    found = []
    column = None
    for number, cells in _table_rows(text):
        lowered = [cell.lower() for cell in cells]
        if "threshold" in lowered:
            column = lowered.index("threshold")
            continue
        if column is None or _is_separator(cells):
            continue
        if len(cells) <= column:
            # A row narrower than its header: the table ended, or is malformed.
            column = None
            continue
        found.append((number, cells[column]))
    return found


# --- 1. the document exists and is well-formed ------------------------------

def trial_boundary_high_exists_and_is_well_formed():
    require(os.path.exists(SPEC_PATH),
            "%s is missing — `BOUNDARY.md §5` defers the Layer-8 and Layer-9 "
            "thresholds to it and `BOUNDARY-RULINGS.md`'s preamble names it"
            % (SPEC_NAME,))
    text = _spec_text()
    # Prose wraps; declarations are matched on whitespace-normalized text so a
    # reflowed paragraph is not mistaken for a deleted promise (the form
    # `t_rulings.py` established for the same job).
    flat = " ".join(text.split())

    require("**Status:** FROZEN on commit." in flat,
            "%s does not declare its frozen status" % (SPEC_NAME,))
    require("**Holding:**" in flat,
            "%s does not state a one-line holding" % (SPEC_NAME,))
    require("Append-only" in flat and "frozen the moment it is committed" in flat,
            "%s no longer declares itself append-only and frozen on commit — the "
            "declaration check 3 enforces" % (SPEC_NAME,))
    require("does not amend it and cannot" in flat,
            "%s no longer states its subordination to BOUNDARY.md — a supplement "
            "that may amend the constitution is not a supplement, and "
            "BOUNDARY.md has no amendment mechanism" % (SPEC_NAME,))
    require("every threshold is deferred" in flat,
            "%s no longer states that every threshold is deferred, which is the "
            "holding this trial exists to keep true" % (SPEC_NAME,))

    for section in REQUIRED_SECTIONS:
        require(" ".join(section.split()) in flat,
                "%s no longer carries the section %r that its own schedule "
                "refers to" % (SPEC_NAME, section))

    for entry in BINDING_RULINGS:
        require("`%s`" % (entry,) in text,
                "%s does not acknowledge %s, which binds it sight-unseen "
                "(BOUNDARY.log line 48) — a document under a discipline it does "
                "not name is a document that will be read as though it were not"
                % (SPEC_NAME, entry))


# --- 2. the committed hash is pinned ----------------------------------------

def trial_the_committed_hash_of_the_spec_is_pinned():
    """The pin moves only in a commit that also carries the ruling.

    `BOUNDARY-HIGH.md §6.2`: the document is append-only from its commit and a
    later ruling supersedes a section **by saying so**. The pin is what makes
    that visible — an edit is red until the pin moves, and moving the pin is an
    edit to this file, in the same diff, where a reviewer sees it.
    """
    require(os.path.exists(SPEC_PATH), "%s is missing" % (SPEC_NAME,))
    actual = hashlib.sha256(_read_bytes(SPEC_PATH)).hexdigest()
    require_equal(actual, SPEC_SHA256,
                  "%s has changed since it was frozen. If that change is "
                  "authorized by a BOUNDARY-RULINGS.md entry, move the pin in "
                  "the same commit; if it is not, the document is a frozen "
                  "artifact under BOUNDARY.md §9.2 and the edit is not lawful"
                  % (SPEC_NAME,))


# --- 3. append-only, against git history ------------------------------------

def trial_the_spec_is_append_only_in_git_history():
    if not os.path.isdir(os.path.join(PROJECT_ROOT, ".git")):
        skip("no .git directory — history cannot be checked from a source export")
    code, _out = _git("rev-parse", "--git-dir")
    if code != 0:
        skip("git is unavailable here; the append-only history check needs a clone")

    current = _read_bytes(SPEC_PATH)
    code, out = _git("log", "--format=%H", "--", SPEC_NAME)
    require(code == 0, "git log failed for %s" % (SPEC_NAME,))
    for sha in out.decode("ascii").split():
        code, blob = _git("show", "%s:%s" % (sha, SPEC_NAME))
        require(code == 0, "git show failed for %s at %s" % (SPEC_NAME, sha[:12]))
        require(current.startswith(blob),
                "%s is NOT append-only: the version committed at %s (%d bytes) "
                "is not a byte-exact prefix of the current file (%d bytes) — "
                "something already written was rewritten or removed "
                "(BOUNDARY.md §9.2, CLAUDE.md §5)"
                % (SPEC_NAME, sha[:12], len(blob), len(current)))


# --- 4. the no-number property ----------------------------------------------

def trial_no_threshold_is_declared_in_the_spec():
    """Every `threshold` cell is the deferral token, and carries no digit.

    The document may **cite** ratified numbers in its prose — `§5 L7`'s
    `F ≥ 950`, `R7` clause 3(c)'s window, the measured `650` of the no-model
    class — because citing is not declaring. What it may not do is put a number
    where a gate constant would live, and a `threshold` column is exactly that
    place: it is the cell `BOUNDARY.md §5`'s own table fills for Layers 1–7 and
    leaves as *specified at Phase 3→4 gate* for these two.
    """
    text = _spec_text()
    cells = _threshold_cells(text)
    require(len(cells) >= MIN_DEFERRED_CLAUSES,
            "%s declares %d threshold cells; §2 states the measures for %d "
            "clauses-to-be, and a document that lost its tables would satisfy "
            "the no-digit check by having nothing left to check"
            % (SPEC_NAME, len(cells), MIN_DEFERRED_CLAUSES))
    for number, cell in cells:
        require(not any(ch.isdigit() for ch in cell),
                "%s line %d: a threshold cell carries a digit (%r). No number is "
                "declared in this document: R2 binds it in its own text and "
                "requires the discrimination arithmetic recorded BEFORE a gate "
                "binds, so a threshold written here — with no artifact, no "
                "measure and no baseline behind it — is a number in a table and "
                "not a test (R2 obligation 4)" % (SPEC_NAME, number, cell))
        require_equal(cell, DEFERRAL_TOKEN,
                      "%s line %d: a threshold cell does not read the deferral "
                      "token. Every one defers, in the same words, so that a "
                      "clause cannot lose its deferral by being phrased "
                      "differently" % (SPEC_NAME, number))


def trial_no_layer_8_or_9_gate_exists_anywhere():
    """`R2`'s order, as an inventory — advanced when the order advances.

    Stage A has not run, so no Layer-8 or Layer-9 trial directory, adapter or
    engine file exists; and no gate constant cites this document, or `§5`'s
    deferral cell, as its authority. `t_rulings.py`'s registry is where a gate
    acquires an authority, and a Layer-8 row appearing there before a ruling
    exists would be a threshold that skipped the arithmetic.

    When Stage A runs, the absences below move to presences under a dated note,
    in the form `l6/t_attainability_b.py` and `l7/t_attainability.py` each took —
    advanced one step, never weakened.
    """
    for rel in LAYER_8_9_PRESENT_SINCE_STAGE_A:
        path = os.path.join(PROJECT_ROOT, *rel.split("/"))
        require(os.path.exists(path),
                "%s does not exist. BOUNDARY-HIGH.md §6.1's Stage-A row was "
                "executed at [L7] [ASCEND] layer-8 stage A and this inventory "
                "records it; a path that disappeared is a Stage A that was "
                "undone, which is not something a later session may do quietly"
                % (rel,))
    for rel in LAYER_8_PRESENT_SINCE_STAGE_B:
        path = os.path.join(PROJECT_ROOT, *rel.split("/"))
        require(os.path.exists(path),
                "%s does not exist. BOUNDARY-HIGH.md §6.1's Stage-B row was "
                "executed at [L7] [ASCEND] layer-8 stage B, after the ruling "
                "R9 that §6.2 sends every deferred number to, and this "
                "inventory records it" % (rel,))
    for rel in LAYER_8_PRESENT_SINCE_STAGE_C:
        path = os.path.join(PROJECT_ROOT, *rel.split("/"))
        require(os.path.exists(path),
                "%s does not exist. BOUNDARY-HIGH.md §6.1's Stage-C and Stage-D "
                "rows were executed at [L8] [ASCEND] and this inventory records "
                "it; a path that disappeared is a claimed layer being undone, "
                "which is not something a later session may do quietly" % (rel,))
    for rel in LAYER_9_PRESENT_SINCE_STAGE_B:
        path = os.path.join(PROJECT_ROOT, *rel.split("/"))
        require(os.path.exists(path),
                "%s does not exist. BOUNDARY-HIGH.md §6.1's Stage-B row was "
                "executed at [L8] [ASCEND] layer-9 stage B, after the ruling "
                "R10 that §6.2 sends every deferred number to, and this "
                "inventory records it — for the last time, because §5's ladder "
                "has nine rows" % (rel,))
    for rel in MANDATORY_IMPOSSIBILITY:
        path = os.path.join(PROJECT_ROOT, *rel.split("/"))
        require(os.path.exists(path),
                "%s is missing. §6 requires EVERY humility trial to ship a "
                "structural argument, and BOUNDARY-HIGH.md §4.2 makes the "
                "Layer-8 and Layer-9 ones carry a further duty: each says which "
                "of the named kinds applies or that it is a new one, and a new "
                "one is named at its layer's own Stage B, from measurement, by "
                "the document that measures it" % (rel,))
    for rel in LAYER_9_PRESENT_SINCE_STAGE_C:
        path = os.path.join(PROJECT_ROOT, *rel.split("/"))
        require(os.path.exists(path),
                "%s does not exist. BOUNDARY-HIGH.md §6.1's Stage-C and Stage-D "
                "rows were executed at [L9] [ASCEND] layer-9 stages C+D+E, after "
                "the ruling R10 and after the engine-gated batteries, and this "
                "inventory records it — for the last time, because §5's ladder "
                "has nine rows and this is the ninth" % (rel,))
    # The absence tuple is EMPTY as of 2026-08-10 and is asserted over what
    # remains rather than deleted: see the dated note above
    # LAYER_9_PRESENT_SINCE_STAGE_C. Every path it once held is a presence above.
    remaining = [rel for rel in LAYER_8_9_ABSENT
                 if rel not in LAYER_9_PRESENT_SINCE_STAGE_C]
    for rel in remaining:
        path = os.path.join(PROJECT_ROOT, *rel.split("/"))
        require(not os.path.exists(path),
                "%s exists. R2's standing step orders trials and engine AFTER "
                "the attainability arithmetic — so this trial is where that "
                "inventory is kept and it is advanced by a session that takes "
                "the next step, under a dated note, rather than by one that "
                "quietly finds it stale" % (rel,))

    # The Layer-9 Stage-A directory, held to what a STAGE A may contain. See the
    # dated note above LAYER_9_PRESENT_SINCE_STAGE_A: the pre-read regime is
    # SUCCEEDED and not relaxed — the earlier tuple stays as the record of what
    # that directory was allowed to hold before Stage A ran, and what is asserted
    # now is BOUNDARY-HIGH.md §6.1's Stage-A row and nothing wider.
    for rel in LAYER_9_PRESENT_SINCE_STAGE_A:
        path = os.path.join(PROJECT_ROOT, *rel.split("/"))
        require(os.path.exists(path),
                "%s does not exist. BOUNDARY-HIGH.md §6.1's Stage-A row was "
                "executed at [L8] [ASCEND] layer-9 stage A and this inventory "
                "records it" % (rel,))
    pre_read_dir = os.path.join(PROJECT_ROOT, *LAYER_9_PRE_READ_DIR.split("/"))
    if os.path.exists(pre_read_dir):
        entries = sorted(e for e in os.listdir(pre_read_dir)
                         if not e.startswith(".") and e != "__pycache__")
        require(LAYER_9_PRE_READ_ALLOWED[0] in entries,
                "%s/%s is gone. A Stage A supersedes a pre-read's regime and "
                "never its document: the pre-read is what a later session "
                "scores this arithmetic against, misses included"
                % (LAYER_9_PRE_READ_DIR, LAYER_9_PRE_READ_ALLOWED[0]))
        for entry in entries:
            require(entry in LAYER_9_STAGE_B_ALLOWED,
                    "%s/%s exists. BOUNDARY-HIGH.md §6.1 authorizes the "
                    "artifact, the arithmetic with its drift trial and a ruling "
                    "DRAFT at Stage A, and the engine-gated battery with its "
                    "Stage-B record at Stage B — and orders the adapter, the "
                    "engine and the strains AFTER both"
                    % (LAYER_9_PRE_READ_DIR, entry))
        for entry in entries:
            path = os.path.join(pre_read_dir, entry)
            if os.path.isfile(path):
                body = _read_bytes(path).decode("utf-8")
                # The DECLARATION form and not the mention. This check's own
                # first draft matched the bare token and went red on the
                # pre-read's prose sentence saying it declares no constant,
                # which is a false positive of the pattern and a true negative
                # of the purpose — laws/t_rulings.py's completeness check
                # governs NAMES a trial declares, and a document that names the
                # discipline it is under is doing the opposite of smuggling one.
                # Corrected to the assignment form, which still bites inside a
                # fenced code block, and recorded rather than quietly widened.
                smuggled = re.findall(r"(?m)^\s*((?:GATE|CEILING)_\w*)\s*=",
                                      body)
                require(not smuggled,
                        "%s/%s declares %s. A pre-read declares no constant: "
                        "laws/t_rulings.py's registry is what governs a gate "
                        "constant, and no Layer-9 number exists to register — "
                        "BOUNDARY-HIGH.md §2.4 clause 2 puts each at Layer 9's "
                        "own Stage A"
                        % (LAYER_9_PRE_READ_DIR, entry, ", ".join(smuggled)))
    # Note added 2026-08-10 ([L9] [ASCEND] layer-9 stages C+D+E). THE SWEEP IS
    # SPENT. It forbade `l8_` until [L7]'s Stage C and `l9_` until this one, and
    # in both cases what it was policing is R2's order rather than the file: the
    # arithmetic (BOUNDARY.log line 57), then the human's ruling (line 58), then
    # the engine-gated batteries (line 59), then the engine. That order was kept,
    # so the sweep is replaced by the presence assertion above — and there is no
    # `l10_` to sweep, because §5's ladder has nine rows. What remains checkable
    # is the shape of the directory itself, and it is asserted rather than
    # dropped: every engine file in it belongs to a CLAIMED layer.
    layers_dir = os.path.join(PROJECT_ROOT, "core", "layers")
    engines = sorted(f for f in os.listdir(layers_dir)
                     if f.endswith(".py") and f[:1] == "l" and "_" in f)
    require_equal(len(engines), 9,
                  "core/layers holds %d engine files against §5's nine-row "
                  "ladder: %r. A tenth would be a layer this constitution does "
                  "not have, and a missing one is a claimed layer undone"
                  % (len(engines), engines))

    registry = _read_bytes(RULINGS_REGISTRY).decode("utf-8")
    require(SPEC_NAME not in registry,
            "trials/laws/t_rulings.py cites %s. Thresholds do not live in that "
            "document and never will: BOUNDARY-HIGH.md §6.2 lands every deferred "
            "number in a BOUNDARY-RULINGS.md entry, where every other gate "
            "constant in this project carries its authority" % (SPEC_NAME,))
    require("specified at Phase 3→4 gate" not in registry,
            "trials/laws/t_rulings.py cites §5's Layer-8/Layer-9 deferral cell as "
            "the authority for a gate constant. That cell is the absence of a "
            "threshold, not one — a gate authorized by it is a gate authorized "
            "by nothing")
