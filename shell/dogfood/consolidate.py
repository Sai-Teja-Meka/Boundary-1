"""shell/dogfood/consolidate.py — the store's derived view, at Layer 9.

`[L4] [DOGFOOD]`, upgraded to prospection at `[L5] [DOGFOOD]`, to meta-memory at
`[L6] [DOGFOOD]`, to generation at `[L7] [DOGFOOD]`, to self-description at
`[L8] [DOGFOOD]` and to birth at `[L9] [DOGFOOD]`, which is the last: `§5`'s
ladder has nine rows. `remember` writes episodes and `recall` finds one of them.
This module answers the third question a memory owes its owner — *what does all
of it add up to?* — by folding the store's session summaries through
`core/layers/l9_birth.py` and reading the result back through the
**ordinary query interface** (§7.1): `current`, `asof`, `profile`, `count`,
`consolidation`, `forgetting`, `recall`, `read`, `fired`, `prospection`,
`calibration`, `lineage`, `generate`, `census`, `description`, `emit`, `birth`.
The shell computes no answer of its own; it asks, labels, and formats.

## The shell declares a reading, exactly as the engine does

Layer 4 folds an event into a supersession chain only when its payload reads as
an `(entity, key, value)` assertion under `ASSERTION_FORMS` — *"a declared
reading of the frozen chronicle-family grammars"* (`README-l4 §1`). A session
summary is not in that grammar and never will be: it is prose, and the engine's
facet map is frozen (§9.2). So the reading of a **session** into an assertion is
declared here, in the shell, which is where a reading of a human grammar belongs
(§2.6) — the same move `tok` already makes for the cue surface.

    session summary at store `t`  ->  the summary itself, plus one `attr`
                                      assertion per fact it states about the
                                      project it belongs to

The assertions are emitted in exactly the engine's own form,
`{"kind":"attr","entity":<int>,"key":<str>,"val":<scalar>}`, and nothing else —
which is what makes them **invertible** (`README-l4 §1`), so `read(t)`
regenerates them byte-exactly after their episodes are gone and `profile`
attributes them to a grammar kind instead of abstaining.

## Nothing derived is ever written back

The derived stream is built on demand and thrown away. It is **not** ingested
into the store, and `remember` is still the store's only writer. That is a
deliberate refusal, and the autopsies are the reason: `autopsy/mem0/ANATOMY.md`
records a store in which an inferred fact and a user-stated fact are
indistinguishable once written, and §5 L7's self-pollution law exists because a
memory that promotes its own derivations to observed fact has stopped being a
record. A view recomputed from the episodes cannot drift from them; a derived
event committed beside them can. The price is that the store's own state file
stays a Layer-2 ledger, which `FIELD.md` records as this run's chafe.

## What a `t` means here

The derived stream has its own logical times — one session becomes several
events, so replay `t` and store `t` are different counters (§1.3 owns both, and
neither is the other's index). Every number this module *prints* is a **store**
`t`, translated through `origin`, so the report joins to `BOUNDARY.log` the way
`README.md` says a reader should: on the line, not on arithmetic.

`[L5]`: the replay now runs through `core/layers/l5_prospection.py`, and the
engine emits events of its own. Under `BOUNDARY-RULINGS.md R6` clause 2 a firing
consumes a logical `t` of its own, so **one caller write advances `next_t` by
`1 + f`** and replay `t` is no longer an index into the caller stream at all.
`origin` is therefore a **map** `replay t -> store t`, and a firing is attributed
to the store event whose write satisfied it — which is the honest answer to
*"where did this come from"* and the only one the caller stream can give.

## What `[L6]` changes: the number, and nothing else

The replay now runs through `core/layers/l6_meta_memory.py`, and the whole of
that upgrade is that **every answer this module reads back carries the engine's
own `§7.2` confidence, and the report prints it**. Nothing else moves, and that
is the layer rather than a convenience: `L6State` adds no field to the frozen
`L5State` (`README-l6 §0`), so the derived state this module builds is the one it
built yesterday — same occupancy, same chains, same demotions, same firings — and
what changed is what the engine says about it.

Three consequences, each stated here because each is a fact about *this store*
and not about the layer in general:

  * **the confidence is derived, never stored.** It is recomputed on every read
    of a view that is itself recomputed on every read and thrown away, so there
    is no row anywhere carrying a number somebody could edit — the `[L4]`
    refusal to write derivations back, inherited one layer on;
  * **the shell narrows, it never widens** (`intend.py`'s rule, applied to a
    second reading): `SET_ONCE_KEYS` below is *computed* from the engine's own
    frozen declaration, so this shell cannot call a key set-once that the engine
    does not, and cannot drift from it;
  * **1000 is not a default.** A key that admits updates is answered by its
    latest assertion and the engine has proved it. A set-once key whose chain
    holds `d` mutually exclusive claimants is answered at `permille(1/d)` — 500
    at `d = 2` — and `FIELD.md` records what this project's own history measures.

## What `[L7]` changes: the store confesses its origins

The replay runs through `core/layers/l7_generation.py`, and the upgrade is a
claim about *where every answer came from*, made in three places and through
`§7.1`'s three verbs unchanged:

  * **every answer is rendered with its provenance tag.** `§4.2` is dormant
    before Layer 7 and **binding, never un-bindable, from it** (`§4.2.1-2`): a
    non-abstaining answer carries a valid tag or scores **wrong (0) however
    correct its value is**. So a tag this report used to mention in two places
    is now printed beside every answer it renders — `recall` for content the
    store still holds, `derive` for content it regenerated, `generated` for an
    item it composed (`R8` clause 4's item-lineage, orthogonal to `§4.2.3`'s
    four answer-channel kinds) — and an answer that carries **no** tag is
    printed as `UNTAGGED` rather than laundered into one;
  * **lineage is displayed where it exists.** A derived or generated answer's
    `support` is the `t`s the engine says carry it, so the report translates
    them to store `t` and asks `read` whether each can still be shown. `R8`
    clause 5(a) settled the support reading **shape-only** — a support entry
    must be *ingested*, not *recoverable* — and paid for the weaker claim with
    an **ungated** recoverability rate. This is that rate, on real fuel;
  * **`CERTAIN` is split by its warrant.** `confidence_for` states
    `permille(1/d)` on a declared set-once chain and `CERTAIN` **everywhere
    else**, and `README-l6 §4` recorded the residual that leaves: *a generated
    item has no chain, no distinct-value count and no set-once status, so it
    falls through to `CERTAIN`*. A surface that printed only the number could
    not tell a `1000` the engine **counted** from a `1000` it **defaulted** to.
    So every rendered answer is classified by where its number came from
    (`warrant_of` below), and the closing census prints the tally. On this
    store the finding is total: **no key of this reading is set-once, so not one
    `‰` it prints is measured** — which is the residual `iid 2` was armed to
    surface, one tier in from the generated case it named.

## What `[L8]` changes: the store describes ITSELF

The replay runs through `core/layers/l8_self_description.py`, and the upgrade is
that the report renders **what the store says about its own state** — still
through `§7.1`'s three verbs and no new one, because `BOUNDARY-HIGH.md §5.2`
ratifies introspection a `query` op for the fourth time by the argument `R6`
clause 2 and `R8` clause 2 already carried. Three additions, and the third is a
promise being kept:

  * **the self-description census** (`self_description_lines`) — one
    `{"op":"census","of":…}` per declared subject, answered from state and
    **tagged `aggregate` under `R9` clause 4's reading (B)** with `generated`
    lineage beside it (`R9` clause 5), or ABSTAINED on where the state does not
    determine the answer. The grounded rows print their grounding cites; the
    abstaining rows print why the state is silent, because `§3.0` pays a correct
    abstention exactly what it pays a correct answer;
  * **the self-description ledger** (`{"op":"description"}`) — `L8State`'s one
    field, read back through `§7` like every other diagnostic. On this store's
    fuel it is EMPTY, because the `[L4]` refusal to write derivations back means
    no census answer is ever re-ingested, so it answers `absent` with an empty
    support: `§4.2.3`'s single bearer used where it actually fits;
  * **reading (B) on the diagnostics** (`diagnostic_lines`) — `iid 3`'s shell
    half. `R9` clause 4 makes reading (B) *available* to the six untagged
    diagnostics and orders it for none, and the engine tags the class `§5 L8`
    makes its subject and no more. So the SHELL declares the reading for the
    answers IT renders: `DIAGNOSTIC_MATERIAL` below states, per op, which `t`s
    that op's fold reads, and the report prints the tag those `t`s support —
    marked as the shell's supply and never as the engine's. Five of the six are
    served. **`count` is structurally blocked** and is rendered as a row rather
    than omitted: it answers off a per-kind counter `§5 L4` never decrements, its
    fold reads no `t` at all, and `§4.2.3` admits an empty `support` only for
    `absent` — the identification `R9` clause 4 declined to make for a fold's
    answer.

## What `[L9]` changes: the store specifies its SUCCESSOR

The replay runs through `core/layers/l9_birth.py`, and the upgrade is that the
report renders **the Layer-1 engine this store's own state specifies** — still
through `§7.1`'s three verbs and no new one, `BOUNDARY-HIGH.md §5.2` having
ratified the emission a `query` op by name for the fifth application of the
argument `R6` clause 2 took for `intend`. Four additions:

  * **the birth section** (`birth_lines`) — `{"op":"emit"}`, rendered as the
    Answer it is: a `value` that is a PAIR (the specification the emitter
    declares and the codec its successor runs), `aggregate` under `R10` clause
    6(a)'s reading (B), `generated` lineage beside it (`R10` clause 4), and a
    caption that carries **the cost of the view** — `R10` clause 6(b) rules
    *"alone"* a property of the emitter's committed source and rules in the same
    sentence that **a source restriction is checkable and is NOT falsifiable by
    replay**. That sentence is printed where a reader of the number will see it;
  * **the ledger** (`{"op":"birth"}`) — `L9State`'s one field, read back through
    `§7` like every other ledger. It is **UNTAGGED and stays untagged**: `R10`
    clause 6(a) takes reading (B) on an EMISSION and for nothing else, so
    supplying a `(B)` tag here would be the shell taking a reading no ruling
    gave. `README-l9 §1.5` picks Layer 7's precedent over Layer 8's for exactly
    this reason, and the surface prints `UNTAGGED` and says why;
  * **`lost_kind`'s propagation into the successor**, rendered as the DECLARED
    READING it is. `R10` clause 5 rules that where two lawful readings of one
    state disagree the artifact declares the reading or the answer abstains, and
    records the consequence: *no fuel's derived specification carries an `intend`
    shape, so a successor built from this self-model has no codec for a kind its
    parent can still return byte-exact.* On this store the divergence the `[L8]`
    census found lands in the successor's own `shapes`, and the section measures
    which kinds it costs rather than restating the clause;
  * **the mandatory census** (`birth_census_lines`) — and it is a
    PRE-REGISTERED PREDICTION being scored. The post-L8 `PULSE` catalogued THE
    NARROWING PATTERN (`BOUNDARY.log` line 56) over Layers 6, 7 and 8 and staked
    a fourth instance on this layer: *"IT PREDICTS ITS OWN FOURTH INSTANCE — at
    Layer 9 the same shape reads `the reading cannot emit`."* The section states
    Layer 9's discriminating case, measures whether this store's own fuel reaches
    it, prints the arithmetic, and scores the prediction whichever way it went.
"""

from fractions import Fraction

from core.layers import l9_birth as l9
# Five names the Layer-9 module does not re-export, taken from the frozen layer
# that owns each. `l9.write` and `l9.query` remain the whole engine interface
# this module uses; these are vocabulary, not behaviour.
from core.layers.l5_prospection import INTENTION_KIND as ENGINE_INTENTION_KIND
from core.layers.l6_meta_memory import permille, set_once
from core.layers.l8_self_description import (
    PART_KIND, PROFILE_KIND, OBSERVED as ENGINE_OBSERVED,
    SET_ONCE_KEYS as ENGINE_SET_ONCE_KEYS,
)
from core.serialize import encode
from shell.dogfood import event as ev

# The dogfood store is a handful of session summaries; the derived stream is a
# few hundred assertions. A cap generous enough that nothing is evicted unless
# the operator explicitly asks for pressure (`--budget`).
DERIVED_BUDGET = 1 << 22

# The keys a session asserts about its project, in report order. Each is read
# off fields the summary already carries — the `move` flag as given, and the
# `BOUNDARY.log` line verbatim as the session itself wrote it. Nothing here is
# inferred about the world; a fact that is not in the summary is not asserted.
ASSERTED_KEYS = ("layer", "move", "suite", "anchors",
                 "decisions", "files_touched", "open_questions")

# The one key whose assertions are an append log rather than a supersession: a
# session's open questions do not overwrite the previous session's. The chain
# carries them all anyway, and `asof` walks them out — see FIELD.md.
QUESTION_KEY = "open_question"

SUMMARY_KIND = ev.KIND
ASSERTION_KIND = "attr"

# The engine's own name for the confidence of an answer it has proved. Imported
# rather than typed: `1000` appears in this module only as `l9.CERTAIN`, so the
# report cannot state a certainty the engine does not.
CERTAIN = l9.CERTAIN

# The engine's frozen kind for an intention. A stored intention is replayed
# UNCHANGED — the shell's reading of it is the identity, because the payload is
# already in the engine's own grammar and `README-l5 §1.2` admits it only if it
# rebuilds from `(iid, cond, fire)` byte-for-byte. `shell/dogfood/intend.py` is
# where that reading is declared; nothing here may add a field to it.
INTENTION_KIND = ENGINE_INTENTION_KIND

# The three payload kinds THIS reading emits into the derived stream, and the two
# the ENGINE's composition reading needs. Both are read off the engine rather
# than typed beside it, for `SET_ONCE_KEYS`' reason: the shell narrows, it never
# widens, and a typed copy is a second reading waiting to drift.
#
# They are disjoint, and that disjointness IS the generation census's finding:
# `COMPOSITION_FORM` determines a `profile` item from two `part` assertions, and
# a store whose fuel is session prose contains neither — so under this reading no
# answer requires composition and none can carry the `generated` tag. That is a
# property of the READING and not a defect of the layer: the same engine composes
# 160 items on `corpora/l7compose` (`README-l7 §3`).
DECLARED_KINDS = (SUMMARY_KIND, ASSERTION_KIND, INTENTION_KIND)
COMPOSITION_KINDS = (PART_KIND, PROFILE_KIND)

# `R8` clause 4's closed lineage vocabulary — a property of the ITEM, orthogonal
# to `§4.2.3`'s four answer-channel kinds. Read off the engine, never typed.
OBSERVED = ENGINE_OBSERVED
GENERATED = l9.GENERATED

# What the report prints for an answer that carries no `§4.2` tag at all. It is
# NOT one of `§4.2.3`'s kinds and is deliberately not made to look like one: from
# Layer 7 an untagged non-abstaining answer is what `§4.2.2` prices at 0, so the
# surface names it and does not launder it into `derive`.
UNTAGGED = "UNTAGGED"

# Where the `‰` on an answer came from. The classification is a reading of the
# ENGINE's own model (`README-l6 §1.3`, `l6.confidence_for`) and computes no
# number of its own:
#
#   MEASURED  — `confidence_for` COUNTED this answer's evidence. Reachable only
#               on a set-once key, where the number is `permille(1/d)` over the
#               chain's claimants and would have been below 1000 had the chain
#               held a rival. The number is a function of the evidence.
#   NOT_SET_ONCE — `confidence_for` returned `CERTAIN` on its FIRST line, before
#               looking at the chain, because the declared reading does not call
#               the key set-once. Defensible (`the latest assertion is what is in
#               force`) and still a fall-through: no evidence could move it.
#   NO_MODEL  — an op Layer 6 attaches `CERTAIN` to by construction (`read`,
#               `recall`, `profile`, `count`, `fired`, the diagnostics): it
#               returns content regenerated exactly, or it abstains.
#               `README-l6 §4` calls that a non-capability by construction.
#   NO_CHAIN  — a **composed** item: no chain, no distinct-value count, no
#               set-once status, so `confidence_for` is never consulted at all.
#               `README-l6 §4`'s residual proper, `README-l7 §4` states it OPEN,
#               and `iid 2` was armed to make it visible here.
#   DETERMINED — `[L8]`, and the first warrant on this surface that is neither a
#               measurement nor a fall-through. A self-descriptive answer states
#               `CERTAIN` because **the engine answers only where its own state
#               determines the answer, and deciding that is the same computation
#               as deciding whether to answer at all** (`README-l8 §1.4`). The
#               number is therefore a consequence the engine computed. It does
#               NOT close `README-l7 §4`'s residual and `README-l8 §4.3` says so:
#               this is a statement about the census class and not about a
#               generated item.
MEASURED = "measured"
NOT_SET_ONCE = "default:not-set-once"
NO_MODEL = "default:no-model"
NO_CHAIN = "default:no-chain"
DETERMINED = "earned:state-determines"
WARRANTS = (MEASURED, NOT_SET_ONCE, NO_MODEL, NO_CHAIN, DETERMINED)

# The keys of this reading that the ENGINE's frozen reading calls set-once — the
# only keys on which a Layer-6 confidence can be anything but `CERTAIN`.
#
# It is COMPUTED and not typed, which is the whole of its content: `l6.set_once`
# is the authority (`SET_ONCE_KEYS = ("origin",)`, a declared reading of the
# frozen grammars, `README-l6 §1.2`), so this shell can neither call a key
# set-once that the engine does not nor fall out of step with it if the engine's
# reading is ever extended. The shell narrows; it never widens — `intend.py`'s
# rule for the condition vocabulary, applied to the second reading this shell
# declares.
#
# Today it is EMPTY, and that is a measurement rather than an oversight: the one
# key the frozen reading calls set-once is `origin`, and a session summary states
# no origin. `FIELD.md` (2026-08-02) carries the census and what follows from it.
SET_ONCE_KEYS = tuple(k for k in tuple(ASSERTED_KEYS) + (QUESTION_KEY,)
                      if set_once(k))

# The keys the calibration census ASKS about: every key this reading asserts,
# plus every key the engine calls set-once whether this reading asserts it or
# not. The second half is the point — those are the only keys on which a
# confidence can be anything but `CERTAIN`, so a census that asked only about
# what this reading writes could never see a tie and would be reporting its own
# vocabulary rather than the store's certainty. Where the key is never asserted
# the row says so and the engine abstains, which is the honest empty answer.
CENSUS_KEYS = tuple(dict.fromkeys(tuple(ASSERTED_KEYS) + (QUESTION_KEY,)
                                  + tuple(ENGINE_SET_ONCE_KEYS)))


# ---- [L8] the self-description class, and reading (B) on the diagnostics -----

# The FIRING kind this store's own engine emits. It is in the state's per-kind
# counters and this reading emits none of it — the engine does, when a promise is
# kept — so the census asks about it too, for `CENSUS_KEYS`' reason: a census that
# asked only about its own vocabulary would be reporting the shell and not the
# store. On this store it is where `lost_kind` says something surprising.
FIRING_KIND = "reminder"

# The two `query` ops Layer 8 adds, read off the engine and never typed. They are
# ops and not verbs: `§7.1` still declares three, and `BOUNDARY-HIGH.md §5.2`
# ratifies introspection a `query` op for the fourth time by the argument `R6`
# clause 2 and `R8` clause 2 already carried.
CENSUS_OP = l9.CENSUS_OP
DESCRIPTION_OP = l9.DESCRIPTION_OP
SELF_DESCRIPTIVE_OPS = (CENSUS_OP, DESCRIPTION_OP)

# The weights the census probes. `1` is the only weight THIS reading can produce
# — `grammar_weight` reads a payload's `w` field and defaults to 1, and no payload
# this shell emits carries one — so `3` and `7` are probed because they are the
# other two members of `corpora/l8describe`'s alphabet, and asking about them is
# what turns this reading's single-member alphabet from a silence into a ROW.
PROBE_WEIGHTS = (1, 3, 7)

# The six `query` ops that answer non-abstaining with `provenance: null` — the
# layers' own diagnostics, named by `BOUNDARY-HIGH.md §5.1` and measured at
# `[L7] [DOGFOOD]` (`FIELD.md` 2026-08-03). `forgetting` is NOT one of them: it
# carries a valid `absent` tag, which is what makes the seam uneven rather than a
# blanket property of `query`.
DIAGNOSTIC_OPS = ("consolidation", "count", "profile", "prospection",
                  "calibration", "lineage")

# `R9` clause 4's reading (B), DECLARED for this shell's own rendering — the
# fifth declared reading this module carries, after the session→assertion
# reading, the condition vocabulary (`intend.py`), `SET_ONCE_KEYS` and the
# composition kinds. Per diagnostic op: WHICH `t`s that op's fold reads.
#
# The clause makes reading (B) *available* to all six and orders it for none, and
# the engine tags the class `§5 L8` makes its subject and no more. So what is
# supplied below is the SHELL's, it is marked as the shell's everywhere it is
# printed, and it is computed from the engine's own state through `§7.1` — never
# invented and never attributed to the engine.
#
#   consolidation  the interval table and the row tiers      -> the reachable set
#   profile        that entity's chains and irreducible count -> its reachable events
#   prospection    the pending map and the fired ledger      -> their own `t`s
#   calibration    the chains of every set-once key          -> those chains' `t`s
#   lineage        the ledger, keyed by ENTITY and not by `t`
#   count          a per-kind counter, keyed by nothing
#
# THE LAST TWO ARE THE SAME SHAPE AND ONLY ONE OF THEM IS BLOCKED TODAY, which is
# the finding this shell records rather than the seam it was handed:
#
#   * `count` answers off `§5 L4`'s per-kind counter, which is never decremented.
#     Its fold reads NO `t` at all, so reading (B) yields an EMPTY support, and
#     `§4.2.3` admits an empty `support` only for `kind == "absent"` — the
#     identification `R9` clause 4 examined and DECLINED for a fold's answer,
#     because `absent` glosses as *justified negative / abstention-as-answer* and
#     a positive count is neither. BLOCKED, and rendered as a row.
#   * `lineage` reads a ledger keyed by entity, which is the same shape — but on
#     this store the ledger is EMPTY, and an empty ledger's answer IS a justified
#     negative, so `absent` bears it exactly as the engine's own `description` op
#     uses it. Served here, and blocked the moment this reading learns to
#     compose, which `diagnostic_lines` states rather than leaving to be found.
#
# `calibration` is the same distinction drawn the other way: its support is empty
# on this store because no set-once chain exists, and *"no chain holds a rival for
# a slot that admits one"* is a justified negative. Empty-and-negative is servable
# by `absent`; empty-and-positive is not servable at all.
BLOCKED_DIAGNOSTICS = ("count",)
SERVED_DIAGNOSTICS = tuple(op for op in DIAGNOSTIC_OPS
                           if op not in BLOCKED_DIAGNOSTICS)

# How the report marks a tag the SHELL supplied under reading (B) rather than one
# the engine stated. It is deliberately not a bare `§4.2.3` kind: a surface that
# printed `aggregate` where the engine printed nothing would be doing to the
# reader exactly what `UNTAGGED` exists to stop it doing.
SUPPLIED = "(B)"

# What the report prints for a diagnostic reading (B) cannot serve at all.
BLOCKED = "BLOCKED"


# ---- [L9] the successor, its ledger, and the census that scores a prediction --

# The two `query` ops Layer 9 adds, read off the engine and never typed. `emit`
# is `§5 L9`'s capability and `birth` is the ledger's own diagnostic — the shape
# `consolidation` (L4), `prospection` (L5), `calibration` (L6), `lineage` (L7)
# and `description` (L8) established, and `README-l9 §1.5` records that `R10`
# clause 4 rules NO op name and NO ledger shape, so Stage C declared one.
EMIT_OP = l9.EMIT_OP
BIRTH_OP = l9.BIRTH_OP

# The eight fields the engine's specification declares, and their order. Read
# off the engine for `SET_ONCE_KEYS`' reason: a typed copy is a second reading
# waiting to drift, and the census's denominator below is `|SPEC_FIELDS| × K`.
SPEC_FIELDS = l9.SPEC_FIELDS

# The ops whose `CERTAIN` is EARNED rather than defaulted. `[L8]` opened this
# class with the census pair and `[L9]` adds the emission, for `README-l9 §1.4`'s
# reason, which is `README-l8 §1.4`'s one layer on: **this engine emits only where
# its own state determines the specification, and deciding that is the same
# computation as deciding whether to emit at all.** The ledger diagnostic
# (`birth`) is NOT in the class and must not be: it answers for every state there
# is, so its `CERTAIN` is `NO_MODEL`'s by-construction kind — the same
# classification `lineage` and `prospection` carry.
EARNED_OPS = SELF_DESCRIPTIVE_OPS + (EMIT_OP,)

# The untagged ops the shell deliberately does NOT supply reading (B) for, and
# the marker it prints instead of a supply class.
#
# `R10` clause 6(a) takes reading (B) *on an emission* and **for nothing else**,
# on Layer 9's own authority. `birth` is not an emission — it is the ledger's
# diagnostic — so supplying a `(B)` tag for it would be this shell taking a
# reading no ruling gave, which is exactly what `UNTAGGED` exists to stop the
# surface doing in the other direction. `README-l9 §1.5` chose the same way for
# the engine and named the precedent: `description` is TAGGED because `§5 L8`
# makes the state itself that layer's subject, while `lineage` — the ledger
# diagnostic over which events carry composed content — is untagged, and Layer
# 9's subject is the SUCCESSOR. `ops/l9` pins the class at cap 9 in both
# directions, so a later session that tags it does so deliberately; this row
# records the restraint rather than presuming the ruling.
RESERVED_DIAGNOSTICS = (BIRTH_OP,)
RESERVED = "(not taken)"

# `R10` clause 1's VARYING CORE, restated here as a declared reading of this
# shell's own fuel population and claiming nothing about the artifact. The four
# names are the entry's: *"the six derived specifications are pairwise distinct
# on a declared varying core of four fields — `keys`, `header`, `reach`,
# `mean_cost_pm`"*. They are checked against the engine's own `SPEC_FIELDS` at
# import, so a core naming a field this engine does not fold would be a red
# module and not a quiet mislabel.
VARYING_CORE = ("keys", "header", "reach", "mean_cost_pm")
assert set(VARYING_CORE) <= set(SPEC_FIELDS)

# The size of this shell's DECLARED FUEL POPULATION: `K` cumulative prefixes of
# the committed store, evenly cut. `corpora/l9birth` declares six and freezes
# them beside its bytes (`R10` clause 1); a store that grows cannot freeze a
# population, so what is declared here is the RULE that produces one — cut
# `⌈i·n/K⌉` for `i = 1…K` — which is a function of the store and moves with it.
# `K = 6` because that is the number `R10`'s own arithmetic is written at, and a
# census reported against a different `K` would not be comparable to it.
BIRTH_FUELS = 6

# Why a declared specification field is CONSTANT across this store's whole fuel
# population, where this reading has already recorded a cause. A degenerate field
# is a cell a fuel-independent emitter gets for free, so this is where the
# narrowing pattern's fourth instance shows up in the arithmetic even when it
# does not reach the verdict. A field not named here prints so rather than
# borrowing somebody else's reason.
DEGENERACY_CAUSE = {
    "weights": "the [L8] singleton weight alphabet, verbatim: `grammar_weight` "
               "reads a payload's `importance` and this reading emits none",
    "entities": "this store holds exactly ONE project, and the entity id is one "
                "the reading had to invent (FIELD.md, 2026-07-26)",
}


# ---- parsing the facts a log line states ------------------------------------

def layer_of(log_line):
    """The claimed layer from a `[L<n>] …` prefix, or `None`.

    A reading of the line's own leading tag, not a judgement about the project:
    a line that does not open with `[L<digits>]` asserts no layer and none is
    invented for it.
    """
    if not log_line.startswith("[L"):
        return None
    end = log_line.find("]")
    if end < 0:
        return None
    digits = log_line[2:end]
    if not digits or not digits.isdigit():
        return None
    return int(digits)


def tagged(log_line, name):
    """The body of a `<name: …>` tag, or `None`. The first occurrence wins."""
    opener = "<%s:" % name
    start = log_line.find(opener)
    if start < 0:
        return None
    end = log_line.find(">", start)
    if end < 0:
        return None
    return log_line[start + len(opener):end].strip()


# ---- the declared reading ---------------------------------------------------

def assertion(entity, key, value):
    """One `attr` assertion in the engine's own frozen form, and nothing else."""
    return {"kind": ASSERTION_KIND, "entity": entity, "key": key, "val": value}


def facts_of(payload):
    """The `(key, value)` facts one stored session summary states. Ordered."""
    line = payload["log_line"]
    out = []
    layer = layer_of(line)
    if layer is not None:
        out.append(("layer", layer))
    out.append(("move", payload["move"]))
    for name in ("suite", "anchors"):
        body = tagged(line, name)
        if body is not None:
            out.append((name, body))
    for field in ("decisions", "files_touched", "open_questions"):
        out.append((field, len(payload[field])))
    for question in payload["open_questions"]:
        out.append((QUESTION_KEY, question))
    return out


def session_stream(payload, entity):
    """The derived events one stored session becomes: the episode, then its facts.

    The summary is replayed with an `entity` field added. That is the same kind
    of shell-derived surface `tok` already is, and it buys two things the frozen
    engine cannot be asked for: a handle atom, so the episode is reachable by
    cue at Layer 4 (`handle_atom` reads `HANDLE_FIELDS`, and prose has none of
    them), and an actor, so `profile` counts the session against its project
    instead of dropping it.
    """
    episode = dict(payload)
    episode["entity"] = entity
    out = [episode]
    for key, value in facts_of(payload):
        out.append(assertion(entity, key, value))
    return out


def derived_stream(payload, entities):
    """The derived events one **stored** event becomes, whatever kind it is.

    Two kinds, two readings, and the second one is deliberately the identity:

      * a **session summary** becomes its episode plus one assertion per fact it
        states (`session_stream`) — prose read into the engine's grammar;
      * an **intention** is already in the engine's grammar and is replayed
        unchanged. Adding an `entity` field the way `session_stream` does would
        cost it the inversion `README-l5 §1.2` demands and it would never arm.
    """
    if payload.get("kind") == INTENTION_KIND:
        return [dict(payload)]
    return session_stream(payload, entities[payload["project"]])


def project_entities(records):
    """`{project: entity id}` in first-appearance order, from 1.

    Integer ids are the engine's requirement, not a choice: `facet` refuses a
    non-integer entity and `_actor` will not attribute an episode to one. The
    order is the store's own ingestion order, so the mapping is a function of
    the store and is stable for as long as the store only grows.
    """
    out = {}
    for record in records:
        payload = record["payload"]
        if payload.get("kind") != SUMMARY_KIND:
            continue                      # an intention belongs to no project
        name = payload["project"]
        if name not in out:
            out[name] = len(out) + 1
    return out


# ---- the derived state ------------------------------------------------------

def derive(records, budget_cap=DERIVED_BUDGET):
    """Fold the store's events into a Layer-8 state.

    Returns `(state, origin, sessions, entities, refused)`:

      * `origin` — `{replay_t: store_t}`, covering **every** logical time the
        engine assigned, its own firings included (module docstring);
      * `sessions` — `[(store_t, summary_replay_t, last_replay_t)]` for the
        session summaries, in order, so a report can ask `asof` at the instant a
        session ended;
      * `entities` — the `{project: entity}` mapping the reading used;
      * `refused` — `(store_t, payload)` of the first write the budget refused,
        or `None`.

    A refusal is surfaced, never swallowed: an event the budget cannot admit
    stops the replay and is reported as such, because a view built from a
    truncated stream that says so is honest and one that does not is a lie. At
    Layer 5 a refusal is total in a second sense the engine owns — where the
    budget cannot house a firing, the whole transition is refused with `t`
    unspent (`README-l5 §1.4`), so a half-kept promise is not a state this
    replay can reach.

    `[L6]`: the engine is `l6_meta_memory` and the state it returns is the state
    `l5_prospection` returned yesterday — `L6State` adds no field (`README-l6
    §0`), so nothing above this line changes and every answer below it carries a
    confidence.

    `[L7]`: the engine is `l7_generation`, which adds exactly one field — the
    lineage ledger, written by `ingest` because `query` is pure (`README-l7 §0`).
    On this store's fuel it stays **empty**: the ledger only ever records a
    `profile` payload the engine recognises as its own, and this reading emits
    none, so the derived state is the Layer-6 state to the cell and the canonical
    body differs in exactly two branches — the recorded `layer_cap`, which is the
    cap and not the content, and an empty `lineage`. `README-l7 §0`'s *"where
    there is nothing to record it costs nothing"*, on this project's own history
    rather than on a corpus, and asserted in `t_generation.py`.

    `[L8]`: the engine is `l8_self_description`, which adds exactly one field —
    the self-description ledger, keyed by `t` and written by `ingest` because
    `query` is pure, so that `R9` clause 5's *"a self-description IS generated"*
    can reach a re-ingested one (`README-l8 §0.2`). On this store's fuel it stays
    **empty for a reason older than the layer**: the `[L4]` refusal to write
    derivations back means a census answer is never re-ingested, so there is
    nothing for the ledger to mark. THE ZERO-STATE IS THEREFORE THE THIRD IN A
    ROW and each has a different cause — Layer 6 added no field because `§5.1 L6`
    said so, Layer 7 added one this reading gives nothing to record, and Layer 8
    adds one this shell's own five-layer-old refusal keeps empty. The canonical
    body differs from the Layer-7 replay's in exactly two branches, the recorded
    `layer_cap` and an empty `described`, and `t_self_description.py` asserts it.

    `[L9]`: the engine is `l9_birth`, which adds exactly one field — `born`, the
    ascending tuple of logical times at which a CLAIM ABOUT A SUCCESSOR was
    ingested, written by `ingest` because `query` is pure and an engine that
    emits a successor therefore never learns that it did (`README-l9 §0.2`). The
    capability itself is a **view** and costs nothing (`R10` clause 6(b)); what
    costs is one cell per **re-ingested** claim, and this shell re-ingests
    nothing. **THE ZERO-STATE IS THEREFORE THE FOURTH IN A ROW, AND THE FIRST
    WHOSE CAUSE IS A REPEAT** — Layer 6 added no field because `§5.1 L6` said so,
    Layer 7 added one this reading gives nothing to record, Layer 8 added one the
    `[L4]` refusal keeps empty, and Layer 9 adds one **the same refusal keeps
    empty**, which is worth saying rather than counting to four: a store that
    wrote its own derivations back would have paid at both of the last two
    layers, and the single decision that stopped it is five layers old. The
    canonical body differs from the Layer-8 replay's in exactly two branches, the
    recorded `layer_cap` and an empty `born`, and `t_birth.py` asserts it.
    """
    entities = project_entities(records)
    state = l9.make_engine(l9.LAYER, budget_cap=budget_cap)
    origin = {}
    sessions = []
    refused = None
    for record in records:
        payload = record["payload"]
        first = state.next_t
        for derived in derived_stream(payload, entities):
            state, t = l9.write(state, derived)
            if t is None:
                refused = (record["t"], derived)
                break
            for spent in range(t, state.next_t):
                # `t` is the caller event's; everything after it in this
                # transition is a firing the write caused (R6 clause 2).
                origin[spent] = record["t"]
        if refused is not None:
            break
        if payload.get("kind") == SUMMARY_KIND:
            sessions.append((record["t"], first, state.next_t - 1))
    return state, origin, sessions, entities, refused


# ---- reading the state back, only through query() ---------------------------

def ask(state, q, seen=None):
    """One query through the generic interface (§7.1). Never raises (§7.3).

    `seen`, when given, is the list every answer this report renders is recorded
    in as it is rendered — its `§4.2` tag, its `R8` clause 4 lineage where it has
    one, and the warrant of its `‰`. The closing census is a tally of that list
    and NOT a second pass over the state, so what it counts is exactly what the
    reader was shown. `[L7]`.
    """
    answer = l9.query(state, q)
    if seen is not None:
        seen.append(observation(q, answer))
    return answer


# ---- provenance, lineage and the warrant of a number ------------------------

def warrant_of(op, key=None, lineage=None):
    """Where the `‰` on an answer came from — counted evidence, or a fall-through.

    A reading of the engine's OWN model (`l6.confidence_for`) and not a second
    model: the shell states no number, it says which branch of the engine's
    function produced the one it was handed.

      * a **composed** item never reaches `confidence_for` at all — no chain, no
        distinct-value count, no set-once status (`README-l6 §4`);
      * `current` / `asof` on a **set-once** key COUNTS the chain's claimants, so
        the number is a function of this answer's evidence and could be below
        1000;
      * `current` / `asof` on any other key returns `CERTAIN` on the function's
        first line, before the chain is looked at;
      * every other op carries `CERTAIN` by construction.

    `[L8]` adds the one branch that is neither, and it is checked FIRST because a
    self-descriptive answer also carries `generated` lineage and would otherwise
    be filed under `README-l6 §4`'s residual: a census answer's `CERTAIN` is
    EARNED, because the engine answers only where its state determines the answer
    (`README-l8 §1.4`). Filing it as a fall-through would understate the engine
    and filing an ordinary composed item as earned would overstate it, so the two
    are separated rather than merged.

    `[L9]` widens that one branch and nothing else: an **emission** also carries
    `generated` lineage, and its `CERTAIN` is earned by `README-l9 §1.4`'s
    restatement of the same sentence — the engine emits only where its own state
    determines the specification. The ledger diagnostic `birth` is deliberately
    left out of the class (`EARNED_OPS`): it answers for every state there is, so
    its number is `NO_MODEL`'s by-construction kind.
    """
    if op in EARNED_OPS:
        return DETERMINED
    if lineage == GENERATED:
        return NO_CHAIN
    if op in ("current", "asof"):
        return MEASURED if set_once(key) else NOT_SET_ONCE
    return NO_MODEL


def tag_of(answer):
    """The `§4.2` provenance kind an answer carries, or why it carries none.

    Three outcomes and each is printed rather than smoothed: an abstention
    (`§4.2` requires no tag of one — it is the one non-answer `§3.0` pays 1000
    for), a kind from `§4.2.3`'s closed four, or `UNTAGGED` — a non-abstaining
    answer with `provenance: null`, which is exactly what `§4.2.2` prices at 0
    however correct its value is.
    """
    if answer.get("status") != "answer":
        return "abstain"
    prov = answer.get("provenance")
    if not isinstance(prov, dict) or prov.get("kind") is None:
        return UNTAGGED
    return prov["kind"]


def tag_text(answer):
    """The tag as the report prints it: the channel, and the lineage beside it.

    `R8` clause 4 keeps the two claims orthogonal — `kind` says how the answer
    reached the caller and `lineage` says what the item is — so the surface shows
    both rather than collapsing them, which is what makes `derive+generated`
    (a composed item) distinguishable from `derive` (one the engine regenerated
    from a chain it holds).
    """
    tag = tag_of(answer)
    lineage = answer.get("lineage")
    if lineage is None:
        return tag
    return "%s+%s" % (tag, lineage)


def support_of(answer):
    """The `t`s an answer's tag cites, as a tuple. Empty for an untagged answer."""
    prov = answer.get("provenance")
    if not isinstance(prov, dict):
        return ()
    support = prov.get("support")
    return tuple(support) if isinstance(support, list) else ()


def supply_class(op, tag):
    """Whether reading (B) can serve an UNTAGGED answer of this op — `[L8]`.

    A CLASSIFICATION and not a tag: the tag itself needs the op's own material
    and is computed once, in `diagnostic_lines`, where it can be printed with the
    `t`s that support it. This is what the closing census counts, so that the
    tally of the debt cannot disagree with the section that discharges it.

    Four outcomes. `None` where the engine already tagged the answer or the
    answer abstained; `SUPPLIED` where `DIAGNOSTIC_MATERIAL` names `t`-keyed
    state the fold reads; `BLOCKED` where it does not — which is still `count`
    alone, and `README-l8 §5` is where the engine says why; and `[L9]`'s
    `RESERVED`, where the shell **could** compute a support and refuses to,
    because `R10` clause 6(a) takes reading (B) on an emission and for nothing
    else. The fourth outcome is a separate word on purpose: *cannot* and *may
    not* are different facts about a surface, and merging them would let a
    restraint be read as a blocker or a blocker as a choice.
    """
    if tag != UNTAGGED:
        return None
    if op in RESERVED_DIAGNOSTICS:
        return RESERVED
    if op in BLOCKED_DIAGNOSTICS:
        return BLOCKED
    if op in SERVED_DIAGNOSTICS:
        return SUPPLIED
    return BLOCKED       # an ordinary verb losing its tag is a DIFFERENT finding


def observation(q, answer):
    """One rendered answer, reduced to what the closing census counts."""
    op = q.get("op") if isinstance(q, dict) else None
    key = q.get("key") if isinstance(q, dict) else None
    lineage = answer.get("lineage")
    return {"op": op, "key": key, "status": answer.get("status"),
            "tag": tag_of(answer), "lineage": lineage,
            "supply": supply_class(op, tag_of(answer)),
            "confidence": answer.get("confidence"),
            "warrant": warrant_of(op, key, lineage),
            "support": support_of(answer)}


def recoverable(state, support, seen=None):
    """`(shown, cited)` — how many of a tag's cited `t`s the engine can still produce.

    `R8` clause 5(a) settled `§4.2`'s support reading **shape-only**: a support
    entry must be an **ingested** `t` and need not be a **recoverable** one, with
    the weaker claim said out loud — *provenance certifies that an answer had a
    source, and not that the source can be shown* — and paid for by an **ungated**
    recoverability rate reported beside the gated numbers. This is that rate, and
    it is ungated here too: an answer citing a `t` the budget has taken breaches
    no clause, and the surface reports it rather than gating it.
    """
    shown = 0
    for t in support:
        if ask(state, {"op": "read", "t": t}, seen)["status"] == "answer":
            shown += 1
    return (shown, len(support))


def _store_t(origin, replay_t):
    if replay_t is None:
        return None
    return origin.get(replay_t)


def _replay_t(origin, store_t):
    """The replay `t` of the caller event that came from store `t`, or `None`.

    The inverse of `origin` on its caller entries: the first replay time that
    store event occupied. A firing shares its cause's store `t`, and a firing is
    never first, so the minimum is always the caller's own.
    """
    found = None
    for replay, stored in origin.items():
        if stored == store_t and (found is None or replay < found):
            found = replay
    return found


def current_fact(state, entity, key, origin, seen=None):
    """`(value, store_t, confidence, tag, support)` for `(entity, key)` now, or `None`.

    `[L6]`: the third element is the engine's own `§7.2` confidence in integer
    permille — read off the answer, never computed here. It is `1000` on a key
    the declared reading does not call set-once, because the value in force is
    the latest assertion and that is a thing the engine has proved; it is
    `permille(1/d)` where a set-once chain holds `d` mutually exclusive
    claimants (`README-l6 §1.3`).

    `[L7]`: the fourth and fifth are the answer's own `§4.2` tag and the store
    `t`s it cites. They are appended rather than substituted so that every
    earlier reader of this tuple keeps reading what it read — the value, where it
    was decided, and how sure the engine is — and the provenance is new
    information beside them and not a rearrangement of them.
    """
    answer = ask(state, {"op": "current", "entity": entity, "key": key}, seen)
    if answer["status"] != "answer":
        return None
    support = support_of(answer)
    return (answer["value"],
            _store_t(origin, support[0] if support else None),
            answer["confidence"],
            tag_text(answer),
            tuple(_store_t(origin, t) for t in support))


def history(state, entity, key, origin, upto, seen=None):
    """The whole chain for `(entity, key)`, as `[(store_t, value, confidence)]`.

    Reconstructed by walking `asof` forward and reading each answer's own
    provenance `support` — the assertion the engine says carries the value. No
    engine internals are touched: the history is the sequence of *distinct
    supports* the ordinary as-of query reports across the stream.

    `[L6]`: each step carries the confidence the engine stated **at that
    horizon**, which is not the same number as the one it states now. `asof`
    prices the evidence the answer actually had — the chain up to the asked `t`
    (`README-l6 §1.4`) — so on a set-once key an early step can be certain and a
    later one a coin flip, and the walk shows where certainty was lost.
    """
    out = []
    stamps = set()
    for t in range(upto + 1):
        answer = ask(state, {"op": "asof", "entity": entity, "key": key, "t": t},
                     seen)
        if answer["status"] != "answer":
            continue
        support = support_of(answer)
        stamp = support[0] if support else None
        if stamp is None or stamp in stamps:
            continue
        stamps.add(stamp)
        out.append((_store_t(origin, stamp), answer["value"], answer["confidence"]))
    return out


def collapse(chain):
    """`[(store_t, value, restatements, confidence)]` — equal values folded.

    A session asserts the project's whole state every time, so most assertions
    restate the value already in force. The chain keeps them all (they are what
    `asof` walks); a *history* is the sequence of **changes**, so the display
    folds a run of equal values into the `t` it was first decided at and counts
    the restatements rather than dropping them silently.

    A fold keeps the **last** confidence of the run, which is the one that was
    still in force when the value finally changed: a restatement can only lower
    it (a further claimant on a set-once chain), never raise it, so keeping the
    first would report a certainty the later evidence had already withdrawn.
    """
    out = []
    for store_t, value, conf in chain:
        if out and out[-1][1] == value and type(out[-1][1]) is type(value):
            out[-1][2] += 1
            out[-1][3] = conf
            continue
        out.append([store_t, value, 0, conf])
    return [(t, v, n, c) for t, v, n, c in out]


def claimants_seen(chain):
    """How many mutually exclusive values a walked chain asserted, by §2.4 bytes.

    The engine's own `n_distinct` rule (`README-l6 §1.2`: canonical bytes, not
    Python equality, because `True == 1` there and `true != 1` here) applied to
    the values the *queries* returned — so this is a census of answers and not a
    reach into the state, and the shell still computes no confidence of its own.
    """
    return len({encode(value) for _t, value, _c in chain})


def calibration(state, entity, origin, upto, seen=None):
    """The per-key calibration census: what the store is certain of, and why.

    One row per key the declared reading asserts, each carrying the value in
    force, the number of distinct claimants the chain has held, whether the
    engine's frozen reading calls the key **set-once**, and the confidence the
    engine states. The engine's own `{"op":"calibration"}` diagnostic is read
    beside it (§7.1 — no new verb), so the shell's count of ties and the
    engine's cannot disagree without the report saying so.
    """
    rows = []
    for key in CENSUS_KEYS:
        now = current_fact(state, entity, key, origin, seen)
        chain = history(state, entity, key, origin, upto, seen)
        rows.append({"key": key,
                     "set_once": set_once(key),
                     "asserts": len(chain),
                     "claimants": claimants_seen(chain),
                     "value": None if now is None else now[0],
                     "since": None if now is None else now[1],
                     "confidence": None if now is None else now[2],
                     "tag": None if now is None else now[3],
                     "warrant": warrant_of("current", key)})
    return rows, ask(state, {"op": "calibration"}, seen)


def channels(state, ts=None, seen=None):
    """`{held, derived, gone}` over `ts` (default: the whole derived stream).

    The discriminator is the engine's own, not the shell's: `read`'s provenance
    `kind` is `"recall"` when the episode is still held and `"derive"` when it
    was regenerated from a chain (`l4_consolidation.query`), so counting the two
    separates **still an episode** from **demoted** without touching state.

    That distinction is the whole of `README-l4 §4`'s non-capability: content
    survives demotion and association does not, because `recall` runs over the
    handle index of retained episodes and a demoted event has no posting in it.
    """
    counts = {"held": 0, "derived": 0, "gone": 0}
    span = range(state.next_t) if ts is None else ts
    for t in span:
        answer = ask(state, {"op": "read", "t": t}, seen)
        if answer["status"] != "answer":
            counts["gone"] += 1
        elif answer["provenance"]["kind"] == "recall":
            counts["held"] += 1
        else:
            counts["derived"] += 1
    return counts


def reachability(state, records, sessions, entity, origin, seen=None):
    """Per session: is its episode still readable, and still reachable by cue?

    Two channels, asked separately because Layer 4 separates them: `read(t)` is
    content and `recall(cue)` is association, and `README-l4 §4` states that a
    demoted episode keeps the first and loses the second. The cue used is the
    session's own whole token bag, which no other session's bag contains unless
    it is a strict superset — an ambiguity the answer reports rather than hides.
    """
    out = []
    summaries = [r for r in records if r["payload"].get("kind") == SUMMARY_KIND]
    for (store_t, summary_t, _last), record in zip(sessions, summaries):
        payload = record["payload"]
        read = ask(state, {"op": "read", "t": summary_t}, seen)
        cue = {"entity": entity, "tok": dict(payload["tok"])}
        found = ask(state, {"op": "recall", "cue": cue}, seen)
        hit = None
        if found["status"] == "answer":
            hit = _store_t(origin, found["value"]["t"])
        out.append({"store_t": store_t,
                    "readable": read["status"] == "answer",
                    "recallable": found["status"] == "answer",
                    "recall_t": hit,
                    "tag": tag_text(read)})
    return out


def promises(state, records, origin, seen=None):
    """What the engine did with every intention the store declared.

    Read through the **ordinary query interface** and nothing else (§7.1), which
    is what makes this a report of the engine's behaviour rather than of the
    shell's expectations:

      * `{"op":"fired","iid":I}` is the exactly-once ledger, and it answers with
        a **list** — `dup-fire = 0` is a ratified gate clause, so an intention
        that fired twice has to be visible here and not only in an engine's own
        bookkeeping (`README-l5`, `STAGE-B.md §2`). The list is reported as it
        comes back, never collapsed to its first element.
      * a **pending** intention's own `intend` event is regenerated by
        `{"op":"read","t":t0}` from the pending entry (`README-l5 §1.3`), so a
        promise still waiting can be shown in full without the episode existing.

    Each entry also carries the **provenance kind** of that read-back, because
    at Layer 5 it is the whole of the take-back rule and it points opposite ways
    for the two states a promise can be in: a *pending* intention's event is
    `derive` (the pending entry regenerates it) and a *kept* one's is `recall`
    (nothing regenerates it any more, so where there is room the episode came
    back into the store, and where there was none it is a booked loss and the
    read abstains). `README-l5 §1.3`; `BOUNDARY.log` line 32.

    Returns one entry per stored intention, in ingest order.
    """
    out = []
    for record in records:
        payload = record["payload"]
        if payload.get("kind") != INTENTION_KIND:
            continue
        iid = payload["iid"]
        entry = {"store_t": record["t"], "iid": iid,
                 "cond": payload["cond"], "fire": payload["fire"],
                 "fired": [], "readable": False, "regenerated": False,
                 "provenance": None, "confidence": None}
        answer = ask(state, {"op": "fired", "iid": iid}, seen)
        if answer["status"] == "answer":
            for rec in answer["value"]:
                read_back = ask(state, {"op": "read", "t": rec["t"]}, seen)
                entry["fired"].append({
                    "replay_t": rec["t"],
                    "store_t": _store_t(origin, rec["t"]),
                    "payload": rec["payload"],
                    "provenance": (read_back["provenance"] or {}).get("kind"),
                    "confidence": read_back["confidence"]})
        armed_at = _replay_t(origin, record["t"])
        back = ask(state, {"op": "read", "t": armed_at}, seen)
        entry["readable"] = back["status"] == "answer"
        entry["confidence"] = back["confidence"]
        entry["provenance"] = (back["provenance"] or {}).get("kind")
        if entry["readable"]:
            entry["regenerated"] = (
                encode(back["value"]["payload"]) == encode(payload))
        out.append(entry)
    return out


def describe_condition(cond):
    """One line of prose for any condition the engine can read.

    Generic over the frozen grammar rather than over the shell's narrower
    reading, so a condition this shell would no longer declare still renders as
    itself instead of as a blob — the store outlives the vocabulary that wrote
    it, and a report that could not read an old promise would be the wrong kind
    of shell.
    """
    if not isinstance(cond, dict):
        return encode(cond).decode("utf-8")
    if "op" in cond:
        args = cond.get("args") or []
        inner = [describe_condition(a) for a in args]
        if cond["op"] == "not":
            return "not(%s)" % (inner[0] if inner else "")
        joiner = " and " if cond["op"] == "and" else " or "
        return joiner.join(inner) if len(inner) > 1 else (inner[0] if inner else "")
    p = cond.get("p")
    if p == "count_ge":
        return "count(%s)>=%s" % (cond.get("k"), cond.get("v"))
    if p == "val_ge":
        return "val>=%s" % (cond.get("v"),)
    return "%s=%s" % (p, cond.get("v"))


def describe_fire(fire, width=72):
    """One line for the payload a promise surfaces."""
    if not isinstance(fire, dict):
        return encode(fire).decode("utf-8")
    text = fire.get("text")
    if not isinstance(text, str):
        return encode(fire).decode("utf-8")
    if len(text) > width:
        text = text[:width - 1] + "…"
    return "%s about %s — %s" % (fire.get("kind"), fire.get("about"), text)


def prospection_lines(state, records, origin, indent="  ", seen=None):
    """The promises section: what is pending, what fired, and what it said.

    Every number and every payload here comes back through `§7.1` (`promises`
    above); this function only labels and wraps them.
    """
    entries = promises(state, records, origin, seen)
    shape = ask(state, {"op": "prospection"}, seen)
    lines = []
    if shape["status"] == "answer":
        counts = shape["value"]
        lines.append("%sdeclared         %d intention%s — %d pending, %d fired "
                     "(%d + %d cells)"
                     % (indent, len(entries), "" if len(entries) == 1 else "s",
                        counts["pending"], counts["fired"],
                        counts["pending_cells"], counts["fired_cells"]))
    for entry in entries:
        if entry["fired"]:
            when = entry["fired"][0]
            lines.append("%siid %-3d declared at store t=%-3s  FIRED %s at store "
                         "t=%s (derived t=%s)"
                         % (indent, entry["iid"], entry["store_t"],
                            "once" if len(entry["fired"]) == 1
                            else "%d TIMES" % len(entry["fired"]),
                            when["store_t"], when["replay_t"]))
            for fired in entry["fired"]:
                text = fired["payload"].get("text") \
                    if isinstance(fired["payload"], dict) else None
                lines.append("%s    >> %s" % (indent, text if isinstance(text, str)
                                              else encode(fired["payload"]).decode("utf-8")))
                lines.append("%s       the fired event  read(t=%s) %s‰ "
                             "provenance %s (the fired ledger regenerates it)"
                             % (indent, fired["replay_t"], fired["confidence"],
                                fired["provenance"]))
        else:
            lines.append("%siid %-3d declared at store t=%-3s  PENDING%s"
                         % (indent, entry["iid"], entry["store_t"],
                            "" if entry["readable"]
                            else "  (its own event is no longer readable)"))
            lines.append("%s    surfaces  %s"
                         % (indent, describe_fire(entry["fire"])))
        lines.append("%s    when      %s"
                     % (indent, describe_condition(entry["cond"])))
        lines.append("%s    its own event  %s"
                     % (indent, _promise_episode(entry)))
    lines.extend(_ledger_state_lines(state, records, entries, indent, seen))
    return lines


def _ledger_state_lines(state, records, entries, indent="  ", seen=None):
    """`[L9]`: the ledger's own state, and — this once — the fact that it is CLOSED.

    The prospective cycle has closed four times and there is no fifth arming,
    which is not a gap in this section but the honest row it owes. A condition
    this reading can watch for is a fact a session summary asserts, and the
    fact every one of the four watched for was **a layer being claimed**;
    `§5`'s ladder has nine rows and `BOUNDARY-HIGH.md §6.1`'s schedule ends with
    the Layer-9 arc, so there is no tenth layer to condition on. Saying so in the
    section's own words is what an empty table cannot do.

    The arithmetic beside it is `R6` clause 2's and it is stated as an IDENTITY
    rather than a count, for `ops/dogfood/t_birth_promise.py`'s reason: a figure
    the writing session moves by writing itself into the store is a figure a
    report should not rest on. Both sides are read off this replay — the engine's
    own clock, the caller writes the shell handed it, and the engine's own fired
    ledger as the independent witness.
    """
    shape = ask(state, {"op": "prospection"}, seen)
    if shape["status"] != "answer" or not entries:
        return []
    counts = shape["value"]
    entities = project_entities(records)
    callers = sum(len(derived_stream(record["payload"], entities))
                  for record in records)
    fired = [entry for entry in entries if entry["fired"]]
    exact = [entry for entry in fired
             if entry["readable"] and entry["regenerated"]
             and entry["provenance"] == "recall"]

    lines = []
    if state.next_t >= callers:
        lines.append("%s  R6 clause 2, as an identity on this replay: next_t %d "
                     "− %d caller writes = %d firings, and the engine's own fired "
                     "ledger holds %d. Two independent witnesses, neither a "
                     "constant anybody typed."
                     % (indent, state.next_t, callers, state.next_t - callers,
                        counts["fired"]))
    else:
        lines.append("%s  the replay was TRUNCATED, so the clock identity below "
                     "would be about a prefix of this store and is not printed"
                     % indent)
    if fired:
        lines.append("%s  the take-back, exhibited and not asserted: %d of %d "
                     "fired intentions come back BYTE-EXACT from read(t0) tagged "
                     "`recall` — the episode is still stored, which is what taken "
                     "back MEANS — while each firing itself is tagged `derive`, "
                     "regenerated from the ledger. strain/l5's kept-promise "
                     "asymmetry, both halves, on this project's own history."
                     % (indent, len(exact), len(fired)))
    if counts["pending"] == 0 and fired:
        lines.append("%s  THE LEDGER IS CLOSED — %d fired / 0 pending — AND "
                     "NOTHING IS ARMED IN ITS PLACE, which is this section's "
                     "honest row and not an omission. Every one of the four "
                     "watched for the same kind of fact, a LAYER BEING CLAIMED, "
                     "because that is the kind of fact a session summary asserts "
                     "and this reading can read; §5's ladder has NINE ROWS and "
                     "BOUNDARY-HIGH.md §6.1's schedule ends with the Layer-9 arc, "
                     "so there is no tenth claim to condition on and no later "
                     "fact this reading could watch for. The rule that decided "
                     "all four arming choices — a promise worth arming is one "
                     "whose right moment is a fact this reading can assert, and "
                     "its payload must be the half that arrives with the fact — "
                     "is what refuses the fifth: the schedule has run out of "
                     "moments, not the shell out of questions." % (indent,
                                                                   len(fired)))
    return lines


def _promise_episode(entry):
    """One line for what `read(t0)` says about a promise's own `intend` event.

    The take-back rule, read off `§7.1` (`README-l5 §1.3`): a **pending**
    intention's event is regenerated by the pending entry and comes back
    `derive`; a **kept** one's cannot be regenerated by anything, so `recall` is
    the only honest provenance it can carry and an abstention means the budget
    booked it as a loss rather than taking it back.
    """
    if not entry["readable"]:
        return ("GONE — read(t0) abstains, so the episode was booked into the "
                "forgetting record (confidence %s‰)" % entry["confidence"])
    exact = "byte-exact" if entry["regenerated"] else "NOT byte-exact"
    if entry["fired"]:
        return ("readable %s, %s‰, provenance %s — taken back into the store, "
                "which is the only honest tag once the pending entry is gone"
                % (exact, entry["confidence"], entry["provenance"]))
    return ("readable %s, %s‰, provenance %s — regenerated by the pending entry"
            % (exact, entry["confidence"], entry["provenance"]))


# ---- the report -------------------------------------------------------------

def _fmt(value, width=60):
    text = value if isinstance(value, str) else str(value)
    return text if len(text) <= width else text[:width - 1] + "…"


def calibration_lines(state, entity, origin, upto, indent="  ", seen=None):
    """The calibration census: what the store is certain of, and why it is.

    A confidence surface that only ever printed `1000‰` would be indistinguishable
    from a surface that printed a constant, which is exactly the defect
    `autopsy/GAPMAP.md §2`'s engine thesis convicts four systems of — metadata
    written and never read where it counts. So the section states the *reason*
    beside the number: how many distinct claimants each chain has held, and
    whether the key is one the engine's frozen reading calls **set-once**, which
    is the only condition under which a claimant is a rival rather than an
    update.
    """
    rows, engine_view = calibration(state, entity, origin, upto, seen)
    declared = engine_view["value"]["set_once_keys"] \
        if engine_view["status"] == "answer" else []
    ties = engine_view["value"]["ties"] if engine_view["status"] == "answer" else 0
    levels = engine_view["value"]["tie_levels"] \
        if engine_view["status"] == "answer" else []

    lines = ["", "calibration — what this store says about its own certainty"]
    lines.append("%sengine reading   set-once keys: %s  (l6.SET_ONCE_KEYS, a "
                 "declared reading of the frozen grammars)"
                 % (indent, ", ".join(declared) or "(none)"))
    lines.append("%sthis reading     %d keys asserted, of which set-once: %s  "
                 "(computed from the engine's — the shell narrows, never widens)"
                 % (indent, len(ASSERTED_KEYS) + 1,
                    ", ".join(SET_ONCE_KEYS) or "(none)"))
    lines.append("%sties             %d chain%s hold more than one claimant for "
                 "a slot that admits exactly one%s"
                 % (indent, ties, "" if ties == 1 else "s",
                    "" if not levels
                    else "  (%s)" % ", ".join("d=%d -> %d‰" % (d, c)
                                              for d, c in levels)))
    lines.append("%s%-16s %-10s %-9s %-26s %-6s %-8s %s"
                 % (indent, "key", "asserted", "claimants", "in force", "states",
                    "tag", "warrant"))
    for row in rows:
        if row["confidence"] is None:
            # An abstaining row still states its warrant, in the conditional: on
            # this store the ONE key whose ‰ could ever be measured is the one
            # this reading never asserts, and that sentence is the census's
            # sharpest row rather than an empty one.
            lines.append("%s%-16s %-10s %-9s %-26s %-6s %-8s would be %s"
                         % (indent, row["key"], "0", "0", "(never asserted)",
                            "ABSTAIN", "abstain", row["warrant"]))
            continue
        lines.append("%s%-16s %-10d %-9d %-26s %4d‰ %-8s %s%s"
                     % (indent, row["key"], row["asserts"], row["claimants"],
                        _fmt(row["value"], 26), row["confidence"], row["tag"],
                        row["warrant"],
                        "  SET-ONCE" if row["set_once"] else ""))
    contradicted = [r for r in rows if r["set_once"] and r["claimants"] > 1]
    if contradicted:
        lines.append("%sa set-once chain holding d claimants is answered at "
                     "permille(1/d): %s"
                     % (indent, ", ".join("%s d=%d -> %d‰"
                                          % (r["key"], r["claimants"],
                                             r["confidence"])
                                          for r in contradicted)))
    else:
        lines.append("%sno key of this reading is set-once, so no chain here can "
                     "be CONTRADICTED — a key that admits updates is answered by "
                     "its latest assertion, which the engine has proved, and "
                     "%d‰ is that proof and not a default"
                     % (indent, CERTAIN))
    return lines


# ---- [L7] provenance, lineage, generation, and the warrant of a number -------

def provenance_lines(state, entity, origin, indent="  ", seen=None):
    """What every answer of the decision history cites, and whether it can be shown.

    `§4.2` is dormant before Layer 7 and binding — never un-bindable — from it,
    so from this layer on a tag is not decoration: an answer without a valid one
    scores **wrong (0) regardless of whether its value is correct** (`§4.2.2`).
    This section is that law made visible on the store's own facts.

    The **recoverability** column is `R8` clause 5(a)'s ungated diagnostic, and
    it is ungated here too. That clause settled the support reading **shape-only**
    — a support entry must be an *ingested* `t`, not a *recoverable* one — said
    the weaker claim out loud (*provenance certifies that an answer had a source,
    and not that the source can be shown*) and paid for it with a rate reported
    beside the gated numbers rather than a gate of its own. On this store it
    reads all-recoverable **at every cap**, and the reason is stated rather than
    left looking like a generous budget: `README-l7 §2.3`'s finding one reading
    over, that `current` cites the assertion which ANSWERS it, so the reading
    loses the answer before it can lose the warrant.
    """
    lines = ["", "provenance — what each answer cites, and whether the citation "
                 "can still be shown"]
    lines.append("%s§4.2 binds from Layer 7 and can never be un-bound: a "
                 "non-abstaining answer carries a valid tag or scores 0 however "
                 "correct it is (§4.2.2)." % indent)
    lines.append("%s%-16s %-14s %-22s %s"
                 % (indent, "key", "tag", "cites store t", "still readable"))
    shown = cited = 0
    for key in ASSERTED_KEYS:
        answer = ask(state, {"op": "current", "entity": entity, "key": key}, seen)
        if answer["status"] != "answer":
            lines.append("%s%-16s %-14s %-22s %s"
                         % (indent, key, "abstain", "(nothing to cite)", "n/a"))
            continue
        support = support_of(answer)
        ok, total = recoverable(state, support, seen)
        shown += ok
        cited += total
        lines.append("%s%-16s %-14s %-22s %s"
                     % (indent, key, tag_text(answer),
                        " ".join(str(_store_t(origin, t)) for t in support)
                        or "(none)",
                        "%d of %d" % (ok, total)))
    lines.append("%ssupport recoverable  %d of %d cited t — UNGATED (R8 clause "
                 "5(a) demands INGESTED, not RECOVERABLE)" % (indent, shown, cited))
    if shown == cited:
        lines.append("%s  and it reads all-recoverable at every cap this store "
                     "can be replayed at, for README-l7 §2.3's reason one reading "
                     "over: `current` cites the assertion that ANSWERS it, so the "
                     "reading loses the answer before it can lose the warrant — "
                     "where a chain is shed the answer abstains and there is no "
                     "citation left to be unrecoverable." % indent)
    return lines


def generation(state, entities, seen=None):
    """The generation census: what this store composes, and what it only recalls.

    Read through `§7.1` alone — `{"op":"lineage"}` is the engine's own ledger
    diagnostic in the shape `consolidation` (L4), `prospection` (L5) and
    `calibration` (L6) established, and `{"op":"generate", ...}` is the one op
    Layer 7 adds. The shell asks; it composes nothing itself.

    Returns `(ledger_answer, kind_rows, probes)`, where `kind_rows` is one row
    per kind the ENGINE's composition reading needs — printed even at zero,
    because an emptiness that is not a row is a silence, which is the shape the
    `[L6]` census fixed for `origin` one layer down.
    """
    ledger = ask(state, {"op": "lineage"}, seen)
    rows = []
    for kind in COMPOSITION_KINDS:
        answer = ask(state, {"op": "count", "kind": kind}, seen)
        rows.append((kind, answer["value"] if answer["status"] == "answer" else 0,
                     answer["status"]))
    probes = []
    for name, entity in sorted(entities.items(), key=lambda kv: kv[1]):
        answer = ask(state, {"op": "generate",
                             "cue": {"kind": PROFILE_KIND, "entity": entity}},
                     seen)
        probes.append((name, entity, answer))
    return ledger, rows, probes


def generation_lines(state, entities, indent="  ", seen=None):
    """The mandatory `[L7]` measurement, rendered as rows and not as a sentence.

    The question is `FIELD.md`'s: under this shell's declared reading, does any
    answer over this project's own history **require composition**, and does any
    carry the `generated` tag? The answer is no, twice, and the reason is a
    property of the READING rather than a defect of the layer — which is why the
    rows below are the engine's own counts of the two kinds `COMPOSITION_FORM`
    needs, and not a sentence asserting their absence.
    """
    ledger, rows, probes = generation(state, entities, seen)
    body = ledger["value"] if ledger["status"] == "answer" else {
        "generated": 0, "cells": 0, "by_rung": []}
    lines = ["", "generation — what this store composes, and what it only recalls"]
    lines.append("%sthis reading emits   %s" % (indent, ", ".join(DECLARED_KINDS)))
    lines.append("%scomposition needs    %s  (COMPOSITION_FORM: a `profile` item "
                 "determined by two `part` assertions)"
                 % (indent, ", ".join(COMPOSITION_KINDS)))
    for kind, count, status in rows:
        lines.append("%s  %-14s %6d derived%s"
                     % (indent, kind, count,
                        "  (never derived — the engine's counter abstains)"
                        if status != "answer" else ""))
    for name, entity, answer in probes:
        lines.append("%s  generate(%s)  %s%s"
                     % (indent, name, answer["status"].upper(),
                        "" if answer["status"] != "answer"
                        else "  %s  %d‰" % (tag_text(answer),
                                            answer["confidence"])))
    lines.append("%slineage ledger       %d generated item%s, %d cells%s"
                 % (indent, body["generated"], "" if body["generated"] == 1
                    else "s", body["cells"],
                    "" if not body["by_rung"]
                    else "  " + ", ".join("rung %d: %d" % (r, n)
                                          for r, n in body["by_rung"])))
    if body["generated"] == 0:
        lines.append("%sTHE READING CANNOT COMPOSE, and that is a property of the "
                     "reading and not of the layer: the two kinds the rule needs "
                     "are outside the three this shell emits, exactly as `origin` "
                     "is outside its set-once reading — the shell narrows and "
                     "never widens. The same engine composes 160 items on "
                     "corpora/l7compose (README-l7 §3)." % indent)
    return lines


# ---- [L8] the self-description, and reading (B) on the diagnostics -----------

def census_class(state, entities, seen=None):
    """The declared class of census questions this shell asks of its own store.

    A **declared class** in the shape `corpora/l8describe` ships one in: a fixed
    list of `{"op":"census","of":…}` questions with a label, chosen from this
    reading's own vocabulary and from the vocabulary it deliberately does NOT
    have. The second half is the `[L6]` census's rule one layer on — a census
    that asked only about what this reading writes could never see the state be
    silent, and `§3.0` pays a correct abstention exactly what it pays a correct
    answer, so the silences have to be asked for to be worth anything.

    Every subject value is drawn from a declaration or from the store itself, and
    never from the engine's internals: the kinds are `DECLARED_KINDS` plus the
    firing kind the engine emits plus the two `COMPOSITION_KINDS` this reading
    cannot produce, the keys are `CENSUS_KEYS` (which already includes the
    engine's set-once `origin`), the entities are the reading's own plus the
    id `0` that `project_entities` never mints, and the chain floor `next_t + 1`
    is one no chain in a stream of `next_t` events can reach.
    """
    total = state.next_t
    rows = []

    def add(label, q):
        rows.append((label, q))

    add("reach", {"op": "census", "of": "reach"})
    for kind in tuple(DECLARED_KINDS) + (FIRING_KIND,) + tuple(COMPOSITION_KINDS):
        add("kind=%s" % kind, {"op": "census", "of": "kind", "kind": kind})
    for w in PROBE_WEIGHTS:
        add("weight=%d" % w, {"op": "census", "of": "weight", "w": w})
    for key in CENSUS_KEYS:
        add("key=%s" % key, {"op": "census", "of": "key", "key": key})
    add("chain>=1", {"op": "census", "of": "chain", "min": 1})
    add("chain>=%d" % (total + 1),
        {"op": "census", "of": "chain", "min": total + 1})
    add("pairs", {"op": "census", "of": "pairs"})
    for _name, entity in sorted(entities.items(), key=lambda kv: kv[1]):
        add("entity_pairs=%d" % entity,
            {"op": "census", "of": "entity_pairs", "entity": entity})
    add("entity_pairs=0", {"op": "census", "of": "entity_pairs", "entity": 0})
    add("lost", {"op": "census", "of": "lost"})
    for kind in tuple(DECLARED_KINDS) + (FIRING_KIND,):
        add("lost_kind=%s" % kind,
            {"op": "census", "of": "lost_kind", "kind": kind})
    for bucket in (0, 1):
        add("lost_at=%d" % bucket,
            {"op": "census", "of": "lost_at", "bucket": bucket})
    for w in PROBE_WEIGHTS[:2]:
        add("lost_weight=%d" % w, {"op": "census", "of": "lost_weight", "w": w})
    add("lost_weight_at=(1,0)",
        {"op": "census", "of": "lost_weight_at", "w": 1, "bucket": 0})
    return rows


def self_description(state, entities, seen=None):
    """`(rows, ledger)` — the store's own answers about itself, through `§7.1`.

    Each row is `(label, subject, answer)`; nothing is computed here that the
    engine did not answer, and the abstentions are kept as rows because an
    abstention is the `§5 L8` capability working (`README-l8 §1.2`) and not a
    gap in the report.
    """
    rows = [(label, q["of"], ask(state, q, seen))
            for label, q in census_class(state, entities, seen)]
    return rows, ask(state, {"op": "description"}, seen)


def _cite_span(origin, support):
    """`"N t (store t=a…b)"` for a support set, or `"(none)"`. Never the whole list.

    A census cites the whole reachable set for most subjects, which on this store
    is hundreds of `t`; printing them would bury the claim the citation is for.
    The count is the claim and the span is the evidence's shape, and both come off
    the answer's own support rather than off anything the shell rebuilt.
    """
    if not support:
        return "(none)"
    stored = sorted({s for s in (_store_t(origin, t) for t in support)
                     if s is not None})
    if not stored:
        return "%d t (none of them a caller write)" % len(support)
    return "%d t (store t=%d…%d)" % (len(support), stored[0], stored[-1])


def self_description_lines(state, entities, origin, indent="  ", seen=None):
    """The mandatory `[L8]` measurement: what this store says about ITSELF.

    `§5 L8` is *"introspection answered FROM STATE via the ordinary query
    interface"*, and every row below is one `{"op":"census","of":…}` — no new
    verb here for the fourth time (`BOUNDARY-HIGH.md §5.2`), the same way `intend`
    and `generate` were not new verbs.

    Two things the section must do and does:

      * **a grounded claim prints its grounding cites.** `R9` clause 4 rules a
        self-descriptive answer's support to be the `t`s the fold read (reading
        (B)) under `§4.2.3`'s closed `aggregate` kind, with `R8` clause 4's
        `generated` lineage beside it (`R9` clause 5) — so what the report shows
        is `aggregate+generated` and the cited span, and the reader can see the
        claim's evidence and not only its number;
      * **a silence prints as a scored abstention.** `§3.0` pays a correct
        abstention on an unanswerable question 1000 — exactly what it pays a
        correct answer — so an abstaining row is the capability working, and the
        row says which of the two silences it is: the subject is outside this
        state's own recovered vocabulary, or the record only BOUNDS the answer.

    The second silence is the one this store cannot produce, and that is the
    finding — see the closing lines.
    """
    rows, ledger = self_description(state, entities, seen)
    lines = ["", "self-description — what this store says about its own state"]
    lines.append("%s§5 L8 answered through §7.1's ordinary query interface and no "
                 "new verb; a grounded row is tagged `aggregate` under R9 clause "
                 "4's reading (B) with R9 clause 5's `generated` lineage beside "
                 "it, and a silence is a SCORED abstention (§3.0 pays a correct "
                 "one 1000)." % indent)
    lines.append("%s%-24s %-10s %-22s %s"
                 % (indent, "question", "answers", "tag", "grounded in"))
    grounded = abstained = 0
    for label, subject, answer in rows:
        if answer["status"] != "answer":
            abstained += 1
            lines.append("%s%-24s %-10s %-22s %s"
                         % (indent, label, "ABSTAIN", "—",
                            _silence(subject)))
            continue
        grounded += 1
        lines.append("%s%-24s %-10s %-22s %s"
                     % (indent, label, answer["value"], tag_text(answer),
                        _cite_span(origin, support_of(answer))))
    lines.append("%sgrounded %d of %d declared questions; %d ABSTAIN"
                 % (indent, grounded, len(rows), abstained))

    body = ledger["value"] if ledger["status"] == "answer" else None
    if body is not None:
        lines.append("%sself-description ledger   %d recorded claim%s, %d cells, "
                     "%d still showable   tag %s"
                     % (indent, body["described"],
                        "" if body["described"] == 1 else "s",
                        body["cells"], body["held"], tag_text(ledger)))
    if body is not None and body["described"] == 0:
        lines.append("%s  THE LEDGER IS EMPTY FOR A REASON FIVE LAYERS OLD: it "
                     "marks a self-description the CALLER wrote back, and nothing "
                     "derived is ever written back to this store — so `absent` "
                     "with an empty support is the honest tag, and it is §4.2.3's "
                     "one bearer used where it actually fits (R9 clause 4 declined "
                     "that same reading for a CENSUS, and the difference is that a "
                     "count of reachable events is not a justified negative)."
                     % indent)

    lines.extend(_lost_kind_divergence(state, rows, indent, seen))

    alphabet = _alphabet_seen(rows)
    if len(alphabet) < 2:
        lines.append("%sTHE FORCING REGION IS EMPTY ON THIS FUEL, AND IT IS EMPTY "
                     "BY ARITHMETIC. README-l8 §1.2's middle branch — the state "
                     "only BOUNDS the answer, so the engine abstains rather than "
                     "guess about itself — needs an aggregated (count, mass) "
                     "record against a weight alphabet of THREE members. "
                     "`grammar_weight` reads a payload's `w` field and defaults to "
                     "1; this reading emits no `w` at all, so the alphabet this "
                     "state recovers from itself is %s and `x = count` is uniquely "
                     "solvable at every cap. Not one abstention above is the "
                     "forcing region; every one is a subject this state has never "
                     "seen. THE THIRD TIME THIS READING'S OWN NARROWING HAS "
                     "REMOVED A LAYER'S DISCRIMINATING CASE — no key is set-once "
                     "(L6), the reading cannot compose (L7), the record cannot be "
                     "underdetermined (L8) — and the third time it is a property "
                     "of the READING: the same engine abstains on 18 of 21 forced "
                     "questions on corpora/l8describe (R9 clause 1)."
                     % (indent, "(%s)" % ", ".join(str(w) for w in alphabet)))
    return lines


def _silence(subject):
    """Why the state said nothing — the two silences, named apart.

    Both are `§7.3` abstentions and `§3.0` scores them the same, and they are not
    the same fact about the store: one says the subject is not in this state at
    all, the other says the record holds it and cannot separate it. The report
    distinguishes them because `groundedness` exists for the second.
    """
    if subject in ("weight", "lost_weight", "lost_weight_at"):
        return ("outside this state's own weight alphabet — or, for a `lost_` "
                "subject, the record only BOUNDS it")
    return "the subject is not in this state at all (§7.3)"


def _lost_kind_divergence(state, rows, indent="  ", seen=None):
    """Where `lost_kind` counts an event `read(t)` can still show — measured.

    A finding nobody went looking for, and one only real fuel could produce.
    `lost_kind(K)` is `counts[K] − reachable(K)`, and `reachable` spans the
    Layer-4 row tiers, `verbatim` and the interval table — the three places
    `read(t)` looks FIRST. It does not span the prospection tiers, which
    regenerate a fired event from the fired ledger, so on a store that has kept a
    promise the census reports those firings LOST while `read(t)` returns them
    byte-exact.

    Nothing here is a defect and nothing is a claim about a gate: `R9` clause 1
    binds Layer 8 to `corpora/l8describe`, whose stream carries no `intend`
    payload at all, so the two sets coincide there by construction. It is
    exactly the shape `R9` clause 6 ruled — **at Layer 8 the properties an
    artifact must carry are properties of the (artifact, engine, cap) triple** —
    arriving on a triple nobody chose, which is what this store is for.
    """
    claimed = {}
    for label, subject, answer in rows:
        if subject == "lost_kind" and answer["status"] == "answer" \
                and answer["value"] > 0:
            claimed[label.split("=", 1)[1]] = answer["value"]
    if not claimed:
        return []
    showable = {}
    for t in range(state.next_t):
        got = ask(state, {"op": "read", "t": t}, seen)
        if got["status"] != "answer":
            continue
        kind = got["value"]["payload"].get("kind")
        showable[kind] = showable.get(kind, 0) + 1
    over = []
    for kind, lost in sorted(claimed.items()):
        counted = ask(state, {"op": "count", "kind": kind}, seen)
        held = counted["value"] - lost if counted["status"] == "answer" else None
        still = showable.get(kind, 0) - (held or 0)
        if still > 0:
            over.append((kind, lost, still))
    if not over:
        return []
    return ["%sAND `lost_kind` COUNTS %s THIS STORE CAN STILL SHOW: %s. "
            "`reachable` spans the row tiers, `verbatim` and the interval table "
            "— never the prospection tiers — so a FIRED event is regenerated by "
            "the fired ledger and returns byte-exact from read(t) while the "
            "census calls it lost. Not a defect and not a claim about a gate: "
            "corpora/l8describe carries no `intend` payload, so the two sets "
            "coincide there by construction, and this is R9 clause 6's "
            "(artifact, engine, cap) triple arriving on a triple nobody chose."
            % (indent,
               "EVENTS" if sum(n for _k, _l, n in over) != 1 else "AN EVENT",
               ", ".join("%s %d of %d" % (kind, still, lost)
                         for kind, lost, still in over))]


def _alphabet_seen(rows):
    """The weights this state answered a `weight` census for — its own alphabet."""
    return tuple(int(label.split("=")[1])
                 for label, subject, answer in rows
                 if subject == "weight" and answer["status"] == "answer")


def diagnostic_material(state, entities, records, origin, seen=None):
    """`{op: (kind, support)}` — `R9` clause 4's reading (B), per diagnostic op.

    `iid 3`'s shell half, and the whole of it: the support is computed from the
    engine's own state **through `§7.1`** — a census answer's support for the
    folds over the reachable set, the `fired` ledger and the pending set for
    prospection — so the shell supplies a tag and never invents one. `count` is
    absent from the result: its fold reads no `t`, so there is nothing to return.

    The kind is `aggregate` where the fold read `t`s and `absent` where it read
    none AND the answer is a justified negative. Nothing else is emitted, and no
    schema form is minted (`§9.2`, `README-l7 §5`).
    """
    out = {}

    whole = ask(state, {"op": "census", "of": "reach"}, seen)
    if whole["status"] == "answer":
        out["consolidation"] = ("aggregate", support_of(whole))

    for _name, entity in sorted(entities.items(), key=lambda kv: kv[1]):
        answer = ask(state, {"op": "census", "of": "entity_pairs",
                             "entity": entity}, seen)
        if answer["status"] == "answer":
            out["profile"] = ("aggregate", support_of(answer))
            break

    promised = []
    for entry in promises(state, records, origin, seen):
        armed = _replay_t(origin, entry["store_t"])
        if armed is not None:
            promised.append(armed)
        promised.extend(f["replay_t"] for f in entry["fired"])
    # An empty pending set AND an empty fired ledger is a justified negative —
    # this store has promised nothing — which `absent` bears for `calibration`'s
    # reason below. A non-empty one cites the `t`s the two tiers are keyed by.
    out["prospection"] = (("aggregate", tuple(sorted(set(promised))))
                          if promised else ("absent", ()))

    tied = []
    for key in ENGINE_SET_ONCE_KEYS:
        answer = ask(state, {"op": "census", "of": "key", "key": key}, seen)
        if answer["status"] == "answer":
            tied.extend(support_of(answer))
    out["calibration"] = (("aggregate", tuple(sorted(set(tied)))) if tied
                          else ("absent", ()))

    ledger = ask(state, {"op": "lineage"}, seen)
    composed = (ledger["value"]["generated"]
                if ledger["status"] == "answer" else 0)
    out["lineage"] = ("absent", ()) if not composed else (BLOCKED, ())
    return out


def diagnostic_lines(state, entities, records, origin, indent="  ", seen=None):
    """`iid 3`'s shell half, rendered — and the one blocker rendered beside it.

    The promise `iid 3` carried, armed at `[L7] [DOGFOOD]` and fired on this
    session's own `[L8]` write, asked for exactly this: *at Layer 8 the untagged
    class and the layer's own subject are the same class, and `§4.2.2` has no
    exception for a diagnostic.* `R9` clause 4 answered the half a ruling could
    answer — reading (B) is AVAILABLE to all six and ordered for none — and this
    is the other half, taken by the shell for the answers the shell renders.

    Two disciplines the section keeps, and each is what stops this being a
    laundering:

      * the tag is marked `(B)` everywhere it appears and the engine's own column
        still reads `UNTAGGED`, so no reader can mistake the shell's supply for
        the engine's claim;
      * `count` is a ROW and not an omission. It is the op reading (B) cannot
        serve, its reason is measured rather than quoted, and the row carries the
        number: how many of the `t`s its counter warrants this state can produce.
    """
    material = diagnostic_material(state, entities, records, origin, seen)
    lines = ["", "diagnostics — R9 clause 4's reading (B), supplied by the SHELL"]
    lines.append("%sR9 clause 4 makes reading (B) AVAILABLE to the six untagged "
                 "diagnostics and ORDERS it for none; the engine tags the class "
                 "§5 L8 makes its subject and no more. The `(B)` tags below are "
                 "the SHELL's, computed through §7.1 from the t's each fold reads "
                 "— the engine's own answer still carries provenance: null, and "
                 "the column says so." % indent)
    lines.append("%s%-16s %-10s %-16s %s"
                 % (indent, "op", "engine", "reading (B)", "grounded in"))
    served = 0
    for op in DIAGNOSTIC_OPS:
        got = material.get(op)
        if got is None or got[0] == BLOCKED:
            lines.append("%s%-16s %-10s %-16s %s"
                         % (indent, op, UNTAGGED, BLOCKED,
                            "the fold reads no t — see below"))
            continue
        kind, support = got
        served += 1
        lines.append("%s%-16s %-10s %-16s %s"
                     % (indent, op, UNTAGGED, "%s%s" % (kind, SUPPLIED),
                        _cite_span(origin, support) if support
                        else "(empty — a justified negative, §4.2.3's one bearer)"))
    lines.append("%stagged under reading (B)  %d of %d   (at [L7] [DOGFOOD]: "
                 "0 of %d — the debt this promise was armed against)"
                 % (indent, served, len(DIAGNOSTIC_OPS), len(DIAGNOSTIC_OPS)))
    lines.extend(_count_blocker_lines(state, origin, indent, seen))
    return lines


def _count_blocker_lines(state, origin, indent="  ", seen=None):
    """The blocked row's reason, MEASURED on this store rather than quoted.

    `README-l8 §5` names `count` the op reading (B) cannot serve and states the
    reason structurally. This is that reason on real fuel: per grammar kind, what
    the counter says, how many of those events the reachable fold can still
    ground, and therefore how many `t` of the counter's warrant this state cannot
    produce. The shortfall is measured at the cap the report is being rendered
    at, so `--budget` moves it and a reader can see that it is a measurement.
    """
    lines = []
    rows = []
    for kind in tuple(DECLARED_KINDS) + (FIRING_KIND,):
        counted = ask(state, {"op": "count", "kind": kind}, seen)
        if counted["status"] != "answer":
            continue
        reach = ask(state, {"op": "census", "of": "kind", "kind": kind}, seen)
        held = reach["value"] if reach["status"] == "answer" else 0
        rows.append((kind, counted["value"], held))
    total = sum(n for _k, n, _h in rows)
    grounded = sum(h for _k, _n, h in rows)
    lines.append("%sBLOCKED, and the row is the finding rather than an omission. "
                 "`count` answers off §5 L4's per-kind counter, which is NEVER "
                 "DECREMENTED, so its fold reads no logical time at all — the "
                 "warrant is a number the state kept the SIZE of and not the "
                 "MEMBERS of. Reading (B) therefore yields an EMPTY support, and "
                 "§4.2.3 admits an empty support only for `absent`, which R9 "
                 "clause 4 examined and DECLINED to identify with a fold's answer."
                 % indent)
    for kind, counted, held in rows:
        lines.append("%s  count(%-16s) %5d   reachable %5d   %d t of its warrant "
                     "this state cannot ground"
                     % (indent, kind, counted, held, counted - held))
    lines.append("%s  %d of %d warranting t are groundable at this cap; the "
                 "shortfall is what `absent` would have to stand for."
                 % (indent, grounded, total))
    lines.append("%sTHE BLOCKER IS A CLASS AND NOT AN OP, which is this shell's "
                 "finding for a future ruling and NOT a claim about a gate: "
                 "reading (B) serves exactly the diagnostics whose fold is over "
                 "t-KEYED state, and §4.1's budget is precisely what turns "
                 "t-keyed evidence into a summary — the per-kind counter (L4), "
                 "the aggregated forgetting record (L3), the per-entity rung "
                 "(L7). `lineage` is served here only because its ledger is "
                 "EMPTY; a store that composed would meet the same wall, keyed by "
                 "entity instead of by kind. §4.2.3's support vocabulary has two "
                 "bearers — an enumeration, and `absent`'s emptiness — and none "
                 "for a warrant whose size is known and whose members are gone."
                 % indent)
    lines.append("%s  Three things would unblock it and this shell rules none of "
                 "them: (i) a ruling identifying a counter's answer with `absent` "
                 "— reading (A), which R9 clause 4 declined for a census and "
                 "which is closer to fitting here, the members being genuinely "
                 "gone rather than merely unenumerated; (ii) citing the "
                 "groundable subset with the shortfall declared beside it, in R8 "
                 "clause 5(a)'s own shape of a weaker claim said out loud and "
                 "paid for by an ungated rate — the rate above is what that would "
                 "report; (iii) a schema form for a warrant that is a PREDICATE "
                 "over ingested t, which is the one option §9.2 forbids and "
                 "README-l7 §5 calls an amendment wearing a fix's clothes. Named "
                 "and refused here so a later session inherits the choice rather "
                 "than the discovery." % indent)
    return lines


# ---- [L9] the successor, its ledger, and the census -------------------------

def successor(state, seen=None):
    """The emission Answer, through `§7.1` and nothing else.

    `{"op":"emit"}` is a `query` op — `BOUNDARY-HIGH.md §5.2` ratifies it by
    name, the fifth application of the argument `R6` clause 2 took for `intend` —
    so the shell asks for a successor exactly the way it asks for a count, and
    computes no part of the answer it gets back.
    """
    return ask(state, {"op": EMIT_OP}, seen)


def birth_ledger(state, seen=None):
    """`{"op":"birth"}` — `L9State`'s one field, read through `§7`."""
    return ask(state, {"op": BIRTH_OP}, seen)


def successor_blind_kinds(state, spec, seen=None):
    """The kinds `read(t)` still returns that the SUCCESSOR has no codec for.

    `R10` clause 5's recorded consequence, measured rather than restated. The
    clause rules that where two lawful readings of one state disagree the
    artifact declares the reading or the answer abstains, and it declares one:
    the fold spans the Layer-4 row tiers, `verbatim` and the interval table, and
    **never** the Layer-5 prospection tiers. The entry then records what that
    costs — *no fuel's derived specification carries an `intend` shape, so a
    successor built from this self-model has no codec for a kind its parent can
    still return byte-exact.*

    On this store the shape arrives one tier over: the `[L8]` census already
    found `lost_kind` counting fired `reminder` events that `read(t)` returns
    byte-exact, and this is the same divergence **propagated into the child** —
    the successor's `shapes` is folded from the declared reading, so a kind that
    lives only in a prospection tier is a kind the child cannot code. Nothing
    here is a defect and no gate moves; a declared reading does not make the
    divergence false, it makes it visible.

    Returned as `{kind: n}` over the events `read(t)` answers for, so the count
    is the parent's own capability and not an inference.
    """
    coded = set(spec["shapes"]) if isinstance(spec, dict) else set()
    blind = {}
    for t in range(state.next_t):
        answer = ask(state, {"op": "read", "t": t}, seen)
        if answer["status"] != "answer":
            continue
        kind = answer["value"]["payload"].get("kind")
        if isinstance(kind, str) and kind not in coded:
            blind[kind] = blind.get(kind, 0) + 1
    return blind


def successor_fuels(records, budget_cap=DERIVED_BUDGET, k=BIRTH_FUELS, seen=None):
    """`(fuels, refused)` — one emission per prefix of the DECLARED population.

    `corpora/l9birth` freezes six cumulative prefixes beside its bytes (`R10`
    clause 1). A store that grows cannot freeze a population, so what this shell
    declares is the RULE that produces one — `BIRTH_FUELS` even cuts of the
    committed store — and every emission comes back through `§7.1` like every
    other answer this module renders.

    The replay is the shell's ordinary one at the shell's ordinary cap; only the
    **stopping points** are new. A refusal is surfaced rather than swallowed, for
    `derive`'s reason: a census over a truncated population that says so is
    honest and one that does not is a lie.
    """
    entities = project_entities(records)
    n = len(records)
    if not n or k <= 0:
        return [], None
    # A store shorter than `k` yields fewer than `k` cuts rather than repeating
    # one, and the empty cut is dropped: a prefix of nothing is not a fuel.
    cuts = sorted({c for c in ((i + 1) * n // k for i in range(k)) if c})
    state = l9.make_engine(l9.LAYER, budget_cap=budget_cap)
    out = []
    for i, record in enumerate(records, 1):
        for derived in derived_stream(record["payload"], entities):
            state, t = l9.write(state, derived)
            if t is None:
                return out, record["t"]
        if i in cuts:
            out.append((i, ask(state, {"op": EMIT_OP}, seen)))
    return out, None


def fuel_independent_bound(fuels):
    """`R10` clause 1's theorem, recomputed on the key THIS store induces.

    The entry's arithmetic, stated over `corpora/l9birth`: *"the six derived
    specifications are pairwise distinct on a declared varying core of four
    fields, so any fuel-independent emitter forfeits at least `d·(K−1) = 20` of
    the `S·K = 48` denominator and cannot exceed 583."* `README-l9 §3` records
    why `ascension/l9 §3` recomputes it rather than quoting it: **an engine whose
    states collapsed onto one specification would pass a gate that had quietly
    stopped discriminating**, so the bound must be measured on the key in hand
    and required to lie strictly below the gate.

    This is that computation on the store's own fuel population, and it is
    EXACT rather than a lower bound on the forfeit: for each declared field, a
    fuel-independent emitter may emit one value and scores the number of fuels
    that value happens to match, so the best it can do is the sum of the
    per-field modal multiplicities. Two bounds are returned because they answer
    two different questions — the one over the **declared varying core** alone,
    which is the shape `R10` states, and the one over the **whole declared
    vocabulary**, which is the ceiling an emitter actually faces.
    """
    specs = [answer["value"]["spec"] for _n, answer in fuels
             if answer["status"] == "answer"]
    if not specs:
        return None
    k = len(specs)
    rows = []
    for field in SPEC_FIELDS:
        values = [encode(spec[field]) for spec in specs]
        rows.append((field, len(set(values)),
                     max(values.count(v) for v in set(values))))
    hits = sum(best for _f, _d, best in rows)
    core = sum(best for f, _d, best in rows if f in VARYING_CORE)
    cells = len(SPEC_FIELDS) * k
    core_cells = len(VARYING_CORE) * k
    core_keys = {encode([spec[f] for f in VARYING_CORE]) for spec in specs}
    return {"rows": rows, "k": k,
            "distinct": len(set(encode(spec) for spec in specs)),
            "core_distinct": len(core_keys),
            "hits": hits, "cells": cells,
            "permille": permille(Fraction(hits, cells)),
            "core_hits": core, "core_cells": core_cells,
            "core_permille": permille(Fraction(core, core_cells))}


def birth_census(fuels, bound):
    """`(verdict, why)` — the post-L8 `PULSE`'s fourth instance, SCORED.

    The prediction is on the record and is not this session's to soften
    (`BOUNDARY.log` line 56): *"IT PREDICTS ITS OWN FOURTH INSTANCE — at Layer 9
    the same shape reads `the reading cannot emit`."* Two ways it can come true
    and both are checked, because the pattern's three earlier instances did not
    all take the same form: an emitter that **abstains** removes the case
    outright (Layer 7's shape — `generate` abstains everywhere), and an emitter
    that emits the **same specification at every fuel** removes it just as
    completely by making the bound meet the gate (Layer 6's and Layer 8's shape —
    the discriminating branch is unreachable, not absent).
    """
    if not fuels:
        return "VACUOUS", ("the declared fuel population is empty, so there is "
                           "nothing to score and the census measures nothing")
    silent = [n for n, answer in fuels if answer["status"] != "answer"]
    if silent:
        return "CONFIRMED", ("the reading cannot emit at %d of %d declared "
                             "fuels, which is the prediction's own words"
                             % (len(silent), len(fuels)))
    if bound is None:
        return "VACUOUS", ("every fuel answered and none carried a "
                           "specification, which is a shape neither the clause "
                           "nor this reading has a scoring rule for")
    if bound["permille"] >= CERTAIN:
        return "CONFIRMED", ("every fuel emits and they all emit THE SAME "
                             "specification, so a fuel-independent emitter "
                             "scores the gate exactly and the discriminating "
                             "cell has stopped discriminating")
    return "REFUTED", ("every one of the %d declared fuels emits, the %d "
                       "specifications are pairwise distinct, and a "
                       "fuel-independent emitter is bounded at %d‰ strictly "
                       "below the gate — the discriminating case IS reached on "
                       "this store's own fuel"
                       % (len(fuels), bound["distinct"], bound["permille"]))


def birth_census_lines(records, budget_cap, indent="  ", seen=None):
    """The MANDATORY measurement, and this time it is a prediction being scored.

    `[L6]`, `[L7]` and `[L8]` each owed a measurement and each returned a
    negative that had to be measured to be worth anything. This one is owed to a
    different creditor: the post-L8 `PULSE` proposed THE NARROWING PATTERN as a
    catalog entry and staked a **testable fourth instance** on this layer. A
    confirmed instance and a refuted one are equally findings, and the section is
    written so that either can be read off it without the prose having to agree.
    """
    fuels, refused = successor_fuels(records, budget_cap, seen=seen)
    bound = fuel_independent_bound(fuels)
    verdict, why = birth_census(fuels, bound)

    lines = ["", "%sthe census — a PRE-REGISTERED PREDICTION, scored" % indent]
    lines.append("%s  the prediction   post-L8 PULSE (BOUNDARY.log line 56), "
                 "THE NARROWING PATTERN: \"this project's own dogfood reading "
                 "has now removed the discriminating case of THREE CONSECUTIVE "
                 "LAYERS … AND IT PREDICTS ITS OWN FOURTH INSTANCE — at Layer 9 "
                 "the same shape reads `the reading cannot emit`.\"" % indent)
    lines.append("%s  the case         R10 clause 2 makes Layer 9's gate ONE "
                 "CLAUSE WIDE: conformance, tagging, lineage and B are attained "
                 "for free by any policy that emits a functioning Layer-1 engine, "
                 "so EMISSION GROUNDEDNESS carries the entire discriminating "
                 "burden — and what discriminates inside it is R10 clause 1's "
                 "theorem, that the derived specifications are PAIRWISE DISTINCT, "
                 "which is what stops a fuel-independent emitter reaching the "
                 "gate. That is the case this reading either reaches or removes."
                 % indent)
    if refused is not None:
        lines.append("%s  TRUNCATED — the budget refused an event of store t=%d, "
                     "so the population below is short and the verdict is about "
                     "a prefix of this store" % (indent, refused))
    if not fuels:
        lines.append("%s  the declared population is EMPTY — no census" % indent)
        return lines

    lines.append("%s  population       %d cumulative prefixes of this store "
                 "(K = %d, the number R10's own arithmetic is written at), cut "
                 "at %s stored events"
                 % (indent, len(fuels), BIRTH_FUELS,
                    "/".join(str(n) for n, _a in fuels)))
    lines.append("%s  %-6s %-8s %-6s %-7s %-13s %-6s %s"
                 % (indent, "fuel", "emits", "reach", "header", "mean_cost_pm",
                    "keys", "tag"))
    for n, answer in fuels:
        if answer["status"] != "answer":
            lines.append("%s  %-6d %-8s %s"
                         % (indent, n, "ABSTAIN",
                            "the state reaches nothing, so it determines no "
                            "specification (§7.3, README-l9 §4.2)"))
            continue
        spec = answer["value"]["spec"]
        lines.append("%s  %-6d %-8s %-6d %-7d %-13d %-6d %s"
                     % (indent, n, "yes", spec["reach"], spec["header"],
                        spec["mean_cost_pm"], len(spec["keys"]),
                        tag_text(answer)))

    if bound is not None:
        lines.append("%s  distinct         %d of %d specifications, and %d of %d "
                     "on the declared varying core (%s)"
                     % (indent, bound["distinct"], bound["k"],
                        bound["core_distinct"], bound["k"],
                        ", ".join(VARYING_CORE)))
        for field, distinct, best in bound["rows"]:
            lines.append("%s    %-14s %d distinct value%s   a constant emitter "
                         "hits %d of %d%s"
                         % (indent, field, distinct,
                            "" if distinct == 1 else "s", best, bound["k"],
                            "   [varying core]" if field in VARYING_CORE else ""))
        lines.append("%s  bound            a FUEL-INDEPENDENT emitter scores at "
                     "most %d of %d cells = %d‰ against a gate of %d‰   "
                     "(over the declared core alone: %d of %d = %d‰)"
                     % (indent, bound["hits"], bound["cells"], bound["permille"],
                        CERTAIN, bound["core_hits"], bound["core_cells"],
                        bound["core_permille"]))
        # The half of the prediction that IS visible, priced rather than
        # conceded. A field this reading holds constant across the whole
        # population is a cell a fuel-independent emitter gets for free, so the
        # narrowing shows up in the arithmetic even where it does not reach the
        # verdict — and saying which fields and how many cells is the difference
        # between scoring a prediction and arguing with it.
        degenerate = [(f, best) for f, distinct, best in bound["rows"]
                      if distinct == 1]
        if degenerate:
            free = sum(best for _f, best in degenerate)
            lines.append("%s  the narrowing    %d of %d declared fields are "
                         "DEGENERATE on this fuel, worth %d of the %d cells to a "
                         "constant emitter for free. SO THE PATTERN'S FOURTH "
                         "INSTANCE IS PRESENT IN THE ARITHMETIC AND ABSENT FROM "
                         "THE VERDICT: it shrinks the daylight and does not "
                         "remove the case."
                         % (indent, len(degenerate), len(SPEC_FIELDS), free,
                            bound["cells"]))
            for field, best in degenerate:
                lines.append("%s    %-14s %d free cells   %s"
                             % (indent, field, best,
                                DEGENERACY_CAUSE.get(
                                    field,
                                    "constant across the declared population; "
                                    "this reading has not recorded a cause")))
    lines.append("%s  VERDICT          %s — %s" % (indent, verdict, why))
    return lines


def birth_lines(state, records, origin, indent="  ", seen=None):
    """`§5 L9` on this store: the successor its own state specifies.

    Four things the section must do and does, and each is a clause rather than a
    rendering choice:

      * **the emission is rendered as the Answer it is** — a `value` that is a
        PAIR, `aggregate` under `R10` clause 6(a)'s reading (B), `generated`
        lineage beside it under clause 4, and every field of the specification
        printed, because a surface that showed the number and not the machine
        would be showing the half a reader cannot check;
      * **the view's cost is in the caption and not in a footnote.** `R10` clause
        6(b) rules the self-model may be a VIEW and rules the price in the same
        sentence: *a source restriction is checkable and is NOT falsifiable by
        replay.* Every other clause in this ladder can be broken by a run;
      * **the ledger is UNTAGGED and the row says so**, because clause 6(a) took
        reading (B) on an emission and for nothing else;
      * **`lost_kind` propagates into the child**, and the section measures which
        kinds rather than restating clause 5.
    """
    answer = successor(state, seen)
    lines = ["", "birth — the Layer-1 successor this store's own state specifies"]
    lines.append("%s§5 L9 answered through §7.1's ordinary query interface and no "
                 "new verb (BOUNDARY-HIGH.md §5.2, the fifth application of R6 "
                 "clause 2's argument). THE SELF-MODEL IS A VIEW: it is one fold "
                 "over the reachable set, recomputed on every emit and thrown "
                 "away, which R10 clause 6(b) rules sufficient FROM MEASUREMENT "
                 "— a materialized copy goes stale one ingest later. AND THE "
                 "PRICE IS RULED WITH IT AND IS NOT SOFTENED: `alone` is a "
                 "property of the emitter's COMMITTED SOURCE, and a source "
                 "restriction is CHECKABLE AND NOT FALSIFIABLE BY REPLAY. Every "
                 "other clause in this ladder can be broken by a run; this one "
                 "cannot, and what partly answers it is the EXHIBITED half — a "
                 "successor that does not match its own certificate is caught by "
                 "a run." % indent)

    if answer["status"] != "answer":
        lines.append("%semit             ABSTAIN — this state reaches nothing, so "
                     "it determines no specification. §7.3 says what to do and "
                     "§3.0 pays it exactly what it pays a correct answer; an "
                     "engine that emitted a machine it could not ground would be "
                     "guessing about its own child (README-l9 §4.2)." % indent)
        lines.extend(birth_census_lines(records, state.budget_cap, indent, seen))
        return lines

    spec = answer["value"]["spec"]
    codec = answer["value"]["codec"]
    lines.append("%semit             %s   %d‰   grounded in %s"
                 % (indent, tag_text(answer), answer["confidence"],
                    _cite_span(origin, support_of(answer))))
    lines.append("%s  the value is a PAIR — the specification this store "
                 "declares, and the codec its successor actually runs. R10 "
                 "clause 2's groundedness is TWO-SIDED because the pair is: a "
                 "declared field counts only if it is DERIVED (what the frozen "
                 "derivation derives from the emitter's snapshot alone) and "
                 "EXHIBITED (actually shown by the built successor). Grading "
                 "only the first would make loyalty a tautology; grading only "
                 "the second would make a misdescription invisible." % indent)
    for field in SPEC_FIELDS:
        value = spec[field]
        if isinstance(value, dict):
            shown = "; ".join("%s(%s)" % (k, ", ".join(value[k]))
                              for k in sorted(value))
        elif isinstance(value, list):
            shown = ", ".join(str(v) for v in value) or "(none)"
        else:
            shown = str(value)
        lines.append("%s  %-14s %s" % (indent, field, _fmt(shown, 96)))
    lines.append("%s  %-14s shapes + keys — the LOYAL codec: exactly what the "
                 "specification says the successor is, which is what makes the "
                 "disloyal-successor baseline a thing this store is not"
                 % (indent, "codec"))
    # `iid 4`'s payload, landing where it was aimed. `README-l9 §5.1` calls this
    # *"a measurement it should not re-derive"* and the promise carries it, so
    # the section shows where the fact LANDS and adds nothing to it — the same
    # discipline `iid 2` and `iid 3` were rendered under one and two layers down.
    if len(spec["weights"]) == 1:
        lines.append("%s  and the first of the three facts iid 4 carried into "
                     "this section is the `weights` row above rather than a "
                     "restatement of it: the alphabet is a SINGLETON, so A "
                     "SUCCESSOR EMITTED FROM THIS SELF-MODEL INHERITS A "
                     "SELF-MODEL WITH NO ABSTENTION IN IT — README-l8 §1.2's "
                     "forcing region needs three members and is unreachable in "
                     "the child by the same arithmetic that makes it unreachable "
                     "in the parent. The other two are carried forward below "
                     "unchanged: reading (B) at five of six with `count` blocked, "
                     "and `measured` 0 against `earned` not zero. README-l9 §5.1 "
                     "names this the measurement a Layer-9 DOGFOOD inherits and "
                     "should not re-derive; this section shows where it lands."
                     % indent)

    ledger = birth_ledger(state, seen)
    body = ledger["value"] if ledger["status"] == "answer" else None
    if body is not None:
        lines.append("%sbirth ledger     %d recorded claim%s, %d cells, %d still "
                     "showable   tag %s"
                     % (indent, body["born"], "" if body["born"] == 1 else "s",
                        body["cells"], body["held"], tag_text(ledger)))
        lines.append("%s  UNTAGGED AND LEFT THAT WAY, which is a restraint and "
                     "not an oversight. R10 clause 6(a) takes reading (B) on an "
                     "EMISSION and for nothing else, so a `(B)` tag here would be "
                     "this shell taking a reading no ruling gave — the same "
                     "laundering `UNTAGGED` exists to stop, pointing the other "
                     "way. README-l9 §1.5 chose identically for the engine and "
                     "named the precedent: `description` is tagged because §5 L8 "
                     "makes the STATE its subject, `lineage` is not, and Layer "
                     "9's subject is the SUCCESSOR." % indent)
    if body is not None and body["born"] == 0:
        lines.append("%s  THE FOURTH ZERO-STATE, AND THE FIRST WHOSE CAUSE IS A "
                     "REPEAT: `born` marks a CLAIM ABOUT A SUCCESSOR the caller "
                     "wrote back, and nothing derived is ever written back to "
                     "this store. Layer 6 added no field because §5.1 L6 said so, "
                     "Layer 7 added one this reading gives nothing to record, and "
                     "the last two are both kept empty by ONE decision five "
                     "layers old — the [L4] refusal made against the mem0 defect. "
                     "The capability itself costs nothing at any store (R10 "
                     "clause 6(b)); what this store avoids is the one cell per "
                     "re-ingested claim (README-l9 §0.2)." % indent)

    blind = successor_blind_kinds(state, spec, seen)
    if blind:
        lines.append("%sthe declared reading, and what it costs the CHILD: %s"
                     % (indent, ", ".join("%s %d event%s" % (k, n,
                                                             "" if n == 1 else "s")
                                          for k, n in sorted(blind.items()))))
        lines.append("%s  R10 clause 5 rules that where two lawful readings of "
                     "one state disagree the artifact DECLARES the reading or "
                     "the answer abstains, and the reading is declared: the fold "
                     "spans the Layer-4 row tiers, `verbatim` and the interval "
                     "table and NEVER the Layer-5 prospection tiers. So the "
                     "kinds above are ones THIS STORE STILL RETURNS BYTE-EXACT "
                     "from read(t) and its successor has no codec for — the same "
                     "divergence the [L8] census found in `lost_kind`, "
                     "propagated one generation down. The clause's own recorded "
                     "consequence, arriving on this store: a declared reading "
                     "does not make it false, it makes it VISIBLE. Nothing here "
                     "is a defect and no gate moves." % indent)
    else:
        lines.append("%sthe declared reading costs the child nothing on this "
                     "fuel: every kind read(t) can still show is a kind the "
                     "successor can code (R10 clause 5)." % indent)

    lines.extend(birth_census_lines(records, state.budget_cap, indent, seen))
    return lines


def certainty_lines(seen, indent="  "):
    """Where every `‰` above came from: counted evidence, or a fall-through.

    A tally of the answers this report ACTUALLY rendered — `ask` records each one
    as it is handed over, so this is not a second pass that could disagree with
    the view above it.

    `iid 2`, armed at `[L6] [DOGFOOD]` and fired at `[L7] [ASCEND]`, asked for
    exactly this: *every permille this surface prints over generated content is a
    certainty nobody computed*, and *the 2026-08-02 census measured the blind
    spot — no key of the shell's reading is set-once, so every number the surface
    prints today is 1000 and a fall-through would be invisible in it.* It is
    invisible no longer: the generated case is unreachable under this reading
    (`generation_lines` above), and the residual it named turns out to cover the
    **whole surface** and not a corner of it, because the same `CERTAIN` is
    reached one branch earlier on every ordinary key.
    """
    total = len(seen)
    answered = [row for row in seen if row["status"] == "answer"]
    tally = {w: 0 for w in WARRANTS}
    for row in answered:
        tally[row["warrant"]] = tally.get(row["warrant"], 0) + 1
    tags = {}
    for row in answered:
        tags[row["tag"]] = tags.get(row["tag"], 0) + 1
    untagged_ops = sorted({row["op"] for row in answered
                           if row["tag"] == UNTAGGED})

    lines = ["", "certainty — where every ‰ above came from"]
    lines.append("%s%d answers read back through §7.1 while rendering this view; "
                 "%d abstained" % (indent, total, total - len(answered)))
    lines.append("%s  %-22s %6d   the engine COUNTED this answer's evidence "
                 "(a set-once chain, permille(1/d))"
                 % (indent, MEASURED, tally[MEASURED]))
    lines.append("%s  %-22s %6d   current/asof on a key this reading does not "
                 "call set-once: CERTAIN before the chain is looked at"
                 % (indent, NOT_SET_ONCE, tally[NOT_SET_ONCE]))
    lines.append("%s  %-22s %6d   an op Layer 6 attaches CERTAIN to by "
                 "construction — regenerated exactly, or abstained"
                 % (indent, NO_MODEL, tally[NO_MODEL]))
    lines.append("%s  %-22s %6d   a COMPOSED item: no chain, no claimant count, "
                 "no set-once status (README-l6 §4's residual)"
                 % (indent, NO_CHAIN, tally[NO_CHAIN]))
    lines.append("%s  %-22s %6d   a SELF-DESCRIPTION or an EMISSION: the engine "
                 "answers only where its state determines the answer "
                 "(README-l8 §1.4, README-l9 §1.4)"
                 % (indent, DETERMINED, tally[DETERMINED]))
    if not tally[MEASURED]:
        lines.append("%sNOT ONE ‰ ABOVE IS MEASURED — no key of this reading is "
                     "set-once, so confidence_for returns CERTAIN on its first "
                     "line every time: the residual README-l6 §4 named for a "
                     "generated item, reached one branch earlier on every "
                     "ordinary key, and README-l7 §4 leaves it OPEN." % indent)
    if tally[DETERMINED]:
        lines.append("%sAND %d ARE EARNED, WHICH WAS NEW AT LAYER 8 and is the "
                     "only ‰ this surface prints that is neither counted nor "
                     "defaulted: on the census class and now on the EMISSION the "
                     "engine answers only where its own state determines the "
                     "answer, and deciding that is the same computation as "
                     "deciding whether to answer at all. It does NOT close the "
                     "residual above — README-l8 §4.3 is explicit that this is a "
                     "statement about that class and no evidence either way about "
                     "a generated item, and README-l9 §4.3 records that nothing "
                     "in Layer 9's arithmetic bears on it either way."
                     % (indent, tally[DETERMINED]))
    lines.append("%s§4.2 tags         %s"
                 % (indent, "  ".join("%s %d" % (tag, tags[tag])
                                      for tag in sorted(tags))))
    if untagged_ops:
        lines.append("%sUNTAGGED answers come from the layers' own diagnostic ops "
                     "(%s). §4.2.2 has no exception for a diagnostic, so read "
                     "literally each is an answer that scores 0 however correct it "
                     "is; no §5 L7 denominator contains a diagnostic query, so no "
                     "gated number moves. The surface names them rather than "
                     "laundering them into a kind."
                     % (indent, ", ".join(op for op in untagged_ops if op)))
        fresh = sorted(op for op in untagged_ops
                       if op in RESERVED_DIAGNOSTICS)
        if fresh:
            lines.append("%s  %s joins that class at Layer 9, which is a NEW "
                         "fall-through row and not the old one restated: the six "
                         "R9 clause 4 named are unchanged, `count` is still the "
                         "one of them reading (B) cannot serve, and this one is "
                         "the first the shell could serve and declines to. No "
                         "ruling is presumed in either direction."
                         % (indent, ", ".join("`%s`" % op for op in fresh)))

    # `[L8]`: the same tally, split by whether R9 clause 4's reading (B) reaches
    # the answer. It is counted off the rows the report RENDERED and not off a
    # second pass, so the debt reported here and the section that discharges it
    # cannot disagree — the shape `iid 2`'s certainty census fixed one layer down.
    supplied = [row for row in answered if row["supply"] == SUPPLIED]
    blocked = [row for row in answered if row["supply"] == BLOCKED]
    reserved = [row for row in answered if row["supply"] == RESERVED]
    if supplied or blocked:
        lines.append("%sreading (B)       %d answer%s the shell can tag over %d "
                     "op%s; %d it cannot, over %s — every one a `count`, whose "
                     "fold reads no t (see `diagnostics` above)"
                     % (indent, len(supplied), "" if len(supplied) == 1 else "s",
                        len({row["op"] for row in supplied}),
                        "" if len({row["op"] for row in supplied}) == 1 else "s",
                        len(blocked),
                        ", ".join(sorted({str(row["op"]) for row in blocked}))
                        or "(none)"))
    # `[L9]`: the third column, and it is the one a reader would otherwise have
    # to infer. An op the shell COULD tag and does not is a different fact from
    # one it cannot, and the surface separates them rather than letting a
    # restraint be counted as a blocker.
    if reserved:
        lines.append("%s                  and %d over %s the shell COULD tag and "
                     "DOES NOT: R10 clause 6(a) takes reading (B) on an EMISSION "
                     "and for nothing else, so supplying one for the ledger's own "
                     "diagnostic would be taking a reading no ruling gave. "
                     "README-l9 §1.5 chose the same way for the engine and ops/l9 "
                     "pins the class in both directions, so a later session that "
                     "tags it does so deliberately. NOTHING IS RULED HERE."
                     % (indent, len(reserved),
                        ", ".join(sorted({str(row["op"]) for row in reserved}))))
    return lines


def report(state, origin, sessions, entities, records,
           refused=None, cues=(), all_questions=False, seen=None):
    """The consolidated view, as lines meant to be pasted into a preamble.

    `seen` is the collector every rendered answer is recorded in (`ask` above).
    A caller that passes its own list gets the exact rows the closing census
    tallied, which is how `t_generation.py` checks the census against the view
    rather than against a second replay.
    """
    lines = []
    seen = [] if seen is None else seen
    total = state.next_t
    summaries = [r for r in records if r["payload"].get("kind") == SUMMARY_KIND]
    declared = [r for r in records if r["payload"].get("kind") == INTENTION_KIND]
    lines.append("consolidated view — %s" % ", ".join(sorted(entities)))
    lines.append("  derived by core/layers/l9_birth.py (Layer 9, the ladder's "
                 "top) from %d stored session summaries and %d declared "
                 "intentions" % (len(summaries), len(declared)))
    lines.append("  %d derived events, %d / %d work units, "
                 "nothing written back to the store"
                 % (total, state.occupancy, state.budget_cap))
    lines.append("  every ‰ below is the engine's own §7.2 confidence, derived "
                 "at read time from state it already held and never stored")
    lines.append("  every answer below carries its §4.2 provenance tag — `recall` "
                 "held, `derive` regenerated, `+generated` composed — because from "
                 "Layer 7 an untagged answer scores 0 however correct it is")
    lines.append("  and the store describes ITSELF: §5 L8's census, its "
                 "grounding cites and its scored silences, through the same three "
                 "verbs and no new one (BOUNDARY-HIGH.md §5.2)")
    lines.append("  and now SPECIFIES ITS SUCCESSOR: §5 L9's emission, folded "
                 "from the reachable set as a VIEW and thrown away — R10 clause "
                 "6(b) rules that sufficient and rules the price with it, that "
                 "`alone` is a source restriction and is NOT falsifiable by "
                 "replay")
    if refused is not None:
        lines.append("  TRUNCATED — the budget refused an event of store t=%d; "
                     "everything below covers only what was admitted." % refused[0])

    shape = ask(state, {"op": "consolidation"}, seen)["value"]

    for name, entity in sorted(entities.items(), key=lambda kv: kv[1]):
        lines.append("")
        lines.append("per-project summary — %s (entity %d)" % (name, entity))
        profile = ask(state, {"op": "profile", "entity": entity}, seen)
        if profile["status"] != "answer":
            lines.append("  profile          ABSTAIN — the fold is no longer exact "
                         "(a chain of this entity was shed)")
        else:
            for kind in sorted(profile["value"]):
                count = ask(state, {"op": "count", "kind": kind}, seen)
                globally = count["value"] if count["status"] == "answer" else "n/a"
                lines.append("  %-16s %6d for this project, %s derived in all"
                             % (kind, profile["value"][kind], globally))
            lines.append("  fold             %d‰  tag %s — a fold is regenerated "
                         "exactly or abstained on, so there is nothing here for a "
                         "confidence to vary with (README-l6 §4)"
                         % (profile["confidence"], tag_text(profile)))
        lines.append("  derived schema   %d keys, %d pairs, %d assertions"
                     % (shape["keys"], shape["pairs"], shape["assertions"]))
        lines.append("  episodes held    %d of %d   demotions %d   damaged %d"
                     % (shape["episodes"], total, shape["demotions"],
                        shape["damaged"]))

        lines.append("")
        lines.append("decision history — the value in force, how sure of it, "
                     "what it is tagged, and where it changed")
        for key in ASSERTED_KEYS:
            now = current_fact(state, entity, key, origin, seen)
            if now is None:
                lines.append("  %-16s (never asserted)" % key)
                continue
            lines.append("  %-16s %-38s  %4d‰  %-8s since store t=%s"
                         % (key, _fmt(now[0], 38), now[2], now[3], now[1]))
            changes = collapse(history(state, entity, key, origin, total - 1, seen))
            if len(changes) > 1:
                # A step is annotated with its own as-of confidence only where
                # that confidence is not CERTAIN: the walk then shows exactly
                # where the chain stopped being sure of itself, and says nothing
                # everywhere else (README-l6 §1.4).
                lines.append("      %s" % "  ->  ".join(
                    "%s (t=%s%s)" % (_fmt(v, 24), st,
                                     "" if c == CERTAIN else ", %d‰" % c)
                    for st, v, _n, c in changes))

        lines.extend(calibration_lines(state, entity, origin, total - 1, seen=seen))
        lines.extend(provenance_lines(state, entity, origin, seen=seen))

        lines.append("")
        questions = history(state, entity, QUESTION_KEY, origin, total - 1, seen)
        silent = sum(1 for r in summaries if not r["payload"]["open_questions"])
        lines.append("open questions — aggregate over the whole store")
        lines.append("  recorded         %d across %d sessions  "
                     "(%d sessions recorded none)"
                     % (len(questions), len(sessions), silent))
        asked = current_fact(state, entity, "open_questions", origin, seen)
        if asked is not None:
            lines.append("  latest session   %s open at store t=%s  (%d‰, %s)"
                         % (asked[0], asked[1], asked[2], asked[3]))
        shown = questions if all_questions else [
            q for q in questions if sessions and q[0] == sessions[-1][0]]
        for store_t, text, _conf in shown:
            lines.append("    t=%-3s %s" % (store_t, _fmt(text, 88)))
        if not all_questions and len(shown) < len(questions):
            lines.append("    (%d earlier questions are in the chain — "
                         "`consolidate --questions` prints them all)"
                         % (len(questions) - len(shown)))

    if entities:
        lines.extend(generation_lines(state, entities, seen=seen))
        lines.extend(self_description_lines(state, entities, origin, seen=seen))

    if declared:
        lines.append("")
        lines.append("prospection — the promises this store is keeping")
        lines.extend(prospection_lines(state, records, origin, seen=seen))

    if entities:
        lines.extend(diagnostic_lines(state, entities, records, origin,
                                      seen=seen))
        lines.extend(birth_lines(state, records, origin, seen=seen))

    lines.append("")
    lines.append("what the budget did")
    forgot = ask(state, {"op": "forgetting"}, seen)["value"]
    lines.append("  demotions        %d  (an episode a chain regenerates — "
                 "content kept, cue lost)" % shape["demotions"])
    if declared:
        # Both prospection tiers demote at the door, and after this store kept
        # its first promise the two are different events: an ARMED intention's
        # own `intend` event (the pending entry regenerates it) and a FIRED
        # intention's emitted event (the fired ledger does). Reporting only the
        # first would leave a demotion unattributed at a cap under no pressure
        # at all, which is how this line read before iid 1 fired.
        counts = ask(state, {"op": "prospection"}, seen)["value"]
        lines.append("    of which       ARMED INTENTIONS %d, FIRED EVENTS %d — "
                     "released at the door because the pending set and the "
                     "fired ledger regenerate them (README-l5 §1.3), not pressure"
                     % (counts["pending"], counts["fired"]))
    lines.append("  forgotten        %d events, importance mass %d  (gone)"
                 % (forgot["count"], forgot["mass"]))

    whole = channels(state, seen=seen)
    lines.append("  content channel  read(t) answers for %d of %d derived events "
                 "— %d still episodes, %d regenerated from the chains"
                 % (whole["held"] + whole["derived"], total,
                    whole["held"], whole["derived"]))
    lines.append("  cue channel      recall reaches at most the %d held episodes; "
                 "the %d regenerated events have no posting"
                 % (whole["held"], whole["derived"]))

    entity = min(entities.values()) if entities else 1
    reach = reachability(state, records, sessions, entity, origin, seen)
    summary_ts = [s[1] for s in sessions]
    summary = channels(state, summary_ts, seen)
    readable = sum(1 for r in reach if r["readable"])
    recallable = sum(1 for r in reach if r["recallable"])
    lines.append("  session summaries  %d of %d readable, %d reachable by cue, "
                 "%d demoted" % (readable, len(reach), recallable,
                                 summary["derived"]))
    lost = [r["store_t"] for r in reach if not r["recallable"]]
    if lost:
        lines.append("    unreachable by cue: store t=%s"
                     % " ".join(str(x) for x in lost))

    for raw in cues:
        tokens = raw.split()
        cue = ev.cue_payload(tokens)
        cue["entity"] = entity
        answer = ask(state, {"op": "recall", "cue": cue}, seen)
        if answer["status"] == "answer":
            hit = _store_t(origin, answer["value"]["t"])
            payload = answer["value"]["payload"]
            lines.append("  cue %-24s MATCH  %4d‰  %-8s store t=%s  %s"
                         % (raw, answer["confidence"], tag_text(answer), hit,
                            _fmt(payload.get("log_line", ""), 48)))
        else:
            lines.append("  cue %-24s ABSTAIN  %4d‰  %s"
                         % (raw, answer["confidence"], tag_text(answer)))

    lines.extend(certainty_lines(seen))
    return lines
