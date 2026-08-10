"""core/layers/l9_birth.py — Layer 9: Birth (emit a functioning L1 successor).

Layers 1–7 answer about the **stream**. Layer 8 was the first capability whose
**subject** is the state itself. Layer 9 is the first whose **answer is not a
fact at all**: `§5 L9` is *"Birth — emit a functioning L1 successor from the
self-model alone; successor passes the entire frozen L1 suite"*, so the value an
emission carries is a **machine**, judged by what it does.

The gate is `BOUNDARY-RULINGS.md R10` clause 2 — `successor conformance = 1000`,
`emission groundedness = 1000`, `promotion = 0` with `lineage = 1000`,
`B = 1000`, and a humility ceiling of `≤ 1 of 6` stated over a capability
quantity and never over `F` — bound by clause 1 to `corpora/l9birth` **at its
declared fuel population and declared substrate configuration**
(`budget_cap = raw_cells // 3` per fuel). The design record is
`core/layers/README-l9.md`.

Pure, integer-only (`§2`), built entirely on the frozen Layer-1…8 primitives; it
edits none of them (`§9.2`). Below `layer_cap = 9` the state IS the frozen
Layer-8 state and every verb delegates to it, so `make_engine(8)` is not an
imitation of the self-description engine — it **is** the self-description engine
(`§7.4`), and `humility/l9` measures it at a capability quantity of **0 of 6**.

## The emission is a `query` op, not a fourth verb

`BOUNDARY-HIGH.md §5.2` ratifies it BY NAME — *"Layer 9's emission is a `query`
op by the same argument"* — which is the **fifth** ratification of one argument
after `intend` (`R6` clause 2), `generate` (`R8` clause 2) and introspection
twice: `§7.1` declares **three** operations and `§1.1` says events are the only
fuel. So Layer 9 adds no verb. It adds one class of query it can answer, and
`§7.3` governs the class it cannot — which is what makes a capped-8 engine's
behaviour on Layer 9's own task well defined without any special construction.

## THE SELF-MODEL IS A VIEW, and the cost of that is stated rather than hidden

`R10` clause 6(b) rules that *"from the self-model alone"* is satisfied by a
**view**, and it rules it from measurement rather than preference: `PRE-READ
§7.3` named the condition that would refute it — a materialized self-model that
does **not** go stale — and `ATTAINABILITY.md §5` tested it and found that one
further `ingest` moves the derived `reach` from 1 388 to **1 386**, *downward*,
because the write evicted two events to pay for itself. A stored specification
is a claim about a state the engine has already left, one event later, at the
first opportunity.

So `specification(state)` below is recomputed on every `emit` and **thrown
away**: it costs zero cells, it cannot go stale, and `strain/l9` exhibits the
staleness of the materialization this engine declines to keep rather than
asserting it in prose. That is `README-l6 §0`'s shape — *a stored confidence
would be a claim about evidence that had moved on without it* — reaching the one
layer where the claim is about the engine's own child.

**The cost, in `R10` clause 6(b)'s own words and not softened:** *"alone"* is
then a property of the emitter's **committed source**, and a source restriction
is checkable and is **not falsifiable by replay**. Here it is stronger than the
class-E policy form the ruling was taken on, because `§2.5`'s whitelist and
`§2.6`'s layering rule make it structural: this module cannot import a corpus, a
trial or a generator, and `ops/l9` asserts by `ast` that it does not. What
partly answers the cost is the **exhibited** half of clause 2's two-sided
groundedness — a successor that does not match its own certificate is caught by
a run — and that half is a clause a run CAN break.

## The ONE field, and it is NOT a self-model

`L9State` adds exactly one field and it is a record of what the **caller wrote
back**, in the shape Layer 7's lineage ledger and Layer 8's `described` ledger
each took, for the same structural reason each of those took it: `§7.1` makes
`query` **pure**, so an engine cannot record what it **answered**, only what it
**received**.

`R10` clause 4 rules that an emitted successor specification **is** `generated`
— composed content *about* the store, neither `recall` nor exactly `derive` —
and that a Layer-9 engine therefore marks a re-ingested one **in engine state
keyed by `t`** (never in the payload, `§1.4`). The measurement that made that a
ruling is `ATTAINABILITY.md §6.4`'s: on the **frozen** Layer-8 engine a
re-ingested emission acquires no marker at any rung, because the signature that
writes one is `DESCRIPTION_FORM`'s and a successor specification does not match
it — so the frozen machinery would call it an **observation of the world**,
`§5 L9`'s capital crime committed against itself. Nothing frozen is edited; what
the finding forces is what this engine **owes**, and `born` is the debt paid.

**THE LEDGER CONFESSES AT WRITE TIME**, which is the ingest-lineage precedent
(`README-l7 §0`) and `README-l8 §0.2`'s disclosure discipline applied before the
cost is discovered rather than after. `ATTAINABILITY.md §3.6` **disclaimed**
operational bookkeeping for a Layer-9 engine and named the failure it feared —
*"if a Stage C finds it must WRITE something to emit, that is a cost this
document did not price"*, with the margins recorded at **2–7 cells**, thinner
than Layer 4's. The disclaimer holds exactly as written: **nothing is written to
emit.** What is written is what the CALLER re-ingests, on the one path that can
carry a claim about a successor, and on `corpora/l9birth` it costs **0 cells**,
because that stream carries no `spec`-shaped payload at all. `ops/l9` asserts
that of the whole registry, so a corpus frozen later that did carry one goes red
there rather than surfacing as a drifted anchor hash.

## What the ledger can know, stated as an UPPER BOUND

At `ingest` the engine sees a payload arrive and must decide whether it is a
claim about a successor. It cannot ask itself what it emitted. What it can read
is the payload, under `BIRTH_FORM` below — a DECLARED READING in the shape
`ASSERTION_FORMS` (L4), `INTENTION_FORM` (L5), `SET_ONCE_KEYS` (L6),
`COMPOSITION_FORM` (L7) and `DESCRIPTION_FORM` (L8) already have.

**It cannot verify authorship and does not pretend to.** A specification-shaped
payload somebody else wrote is marked exactly as one this engine emitted,
because nothing in a claim about a successor says who computed it. That is the
conservative side and it is the only side available: a coincidence marks a
foreign claim as generated, which can only make this engine **refuse to
promote** and never promote wrongly — Layer 7's two signatures and Layer 8's
`DESCRIPTION_FORM` took the same side for the same reason.

## What Layer 9 does NOT change

`read`, `read_range`, `recall`, `current`, `asof`, `profile`, `count`, `fired`,
`forgetting`, `lineage`, `generate`, `census` and `description` are the frozen
Layer-8 answers, **byte for byte**, including their `confidence`, their
`provenance` and their `lineage` — which is why `inheritance/l9`'s eight rows are
green for a structural reason and not a lucky one, and why `anchors/l9.json` can
pin a NEGATIVE against `anchors/l8.json`'s own frozen figures on every stream
with no successor specification in it.

**And the declared reading of the reachable set is the frozen Layer-8 one,
imported and not re-implemented.** `R10` clause 5 binds the artifact's
declaration (`_l9derive.REACH_READING`, with `UNREAD_TIERS` naming the two
Layer-5 prospection tiers the fold does not span), and this engine emits under
that reading because `l8.reachable` **is** that reading: the row tiers,
`verbatim` and the interval table, and never `pending` or `fired`. The
consequence is recorded here because it is the reason the clause matters and not
a side effect: **a successor built from this self-model has no codec for a kind
its parent can still return byte-exact.** A declared reading does not make that
false — it makes it visible, and `ascension/l9` asserts the disagreement rather
than the world.
"""

import hashlib
from dataclasses import dataclass, replace
from fractions import Fraction

from core.serialize import encode, decode, check_canonical
from core.layers import l8_self_description as l8
from core.layers.l8_self_description import (
    L8State, CorruptSnapshot,
    CENSUS_OP, DESCRIPTION_OP, CENSUS_SUBJECTS, PREDICATED_SUBJECTS,
    DESCRIPTION_FORM, DESCRIPTION_KIND, DESCRIPTION_FIELDS,
    DESCRIPTION_ENTRY_CELLS, describes_state, census, census_support,
    reachable, chain_lengths, weight_alphabet, compositions,
    bounds_lost_weight, described_cells, description_of, described_held,
)
from core.layers.l7_generation import GENERATED
from core.layers.l6_meta_memory import permille as _permille_fraction
from core.layers.l6_meta_memory import CERTAIN, NO_ANSWER
from core.layers.l3_forgetting import grammar_weight

LAYER = 9

# The same generous default as Layers 1–8, so cross-layer reasoning stays simple.
# `§5 L9` states no footprint clause and `R10` creates none; the gate replays at
# the artifact's DECLARED substrate configuration instead (`R10` clause 1).
DEFAULT_BUDGET = 1_000_000_000

MAGIC = "boundary1-l9-snapshot"
_ENVELOPE_KEYS = frozenset({"magic", "checksum", "body"})


# ---- the declared emission vocabulary ----------------------------------------
#
# `corpora/l9birth` asks ONE query shape and it is a `query` op:
#
#     {"op": "emit"}
#
# `BOUNDARY-HIGH.md §5.2` ratifies that by name. Nothing here is a gate: the six
# ratified numbers live in `trials/_l9tasks.py` where `R10`'s Enforcement puts
# them, and this module never sees one.

EMIT_OP = "emit"

#: The ledger's own diagnostic, read through `§7` rather than out of the state —
#: the shape `consolidation` (L4), `prospection` (L5), `calibration` (L6),
#: `lineage` (L7) and `description` (L8) established for a layer's own ledger.
#:
#: `R10` clause 4 rules **what** a Layer-9 engine owes and rules **no op name and
#: no ledger shape**; `ATTAINABILITY.md §6.4` left the marking to Stage C and
#: `STAGE-B.md §4` records that the ladder therefore *"does not name an accessor"*
#: for it. This is Stage C declaring one, which needs no ruling — and declaring
#: it is what makes the marking a **measurement** rather than a private field
#: nothing can read, which is `autopsy/GAPMAP.md §2`'s engine thesis (*every
#: system autopsied writes the metadata that would make it correct and then never
#: reads it where it counts*) answered on the one field this layer adds.
BIRTH_OP = "birth"

#: The eight fields this engine's specification declares, with the **type** each
#: carries. They are the engine's OWN vocabulary, folded out of its own state —
#: not the artifact's table, which this module may not read and (`§2.6`) could
#: not import if it wanted to. `ops/l9` asserts the two agree, which is the
#: one-reading-two-implementations discipline `ops/l4`–`ops/l8` each established
#: and NOT a licence for either to consult the other.
#:
#: Three are **behavioural** — a successor exhibits `shapes` by what it row-codes,
#: `keys` by what it interns, `header` by what `empty()` costs — and five are
#: **structural**, read off the birth record the successor carries in its own
#: snapshot. `R10` clause 2's two-sided groundedness is stated over exactly that
#: split, and it is the artifact's to declare; what this module declares is the
#: vocabulary it can honestly fold.
SPEC_FIELD_TYPES = {
    "entities": "integer",
    "header": "integer",
    "keys": "array",
    "kinds": "array",
    "mean_cost_pm": "integer",
    "reach": "integer",
    "shapes": "object",
    "weights": "array",
}

SPEC_FIELDS = tuple(sorted(SPEC_FIELD_TYPES))

#: The kind a re-ingested emission wears when a caller writes one back. `§1.4`
#: forbids the engine to add anything to a payload, so this is a reading of what
#: arrives and never a stamp this engine applies.
SPEC_KIND = "spec"

BIRTH_FORM = """A payload is a CLAIM ABOUT A SUCCESSOR iff it is an object whose
`kind` is `spec`, whose remaining field names are a NON-EMPTY SUBSET of the
declared specification fields, and each of whose values carries that field's
declared type — an integer for `entities`, `header`, `mean_cost_pm` and `reach`,
an array for `keys`, `kinds` and `weights`, an object for `shapes`. A SUBSET and
not the whole, because `§7.2` fixes an Answer and not a payload: what a caller
writes back is the caller's choice, and an emission rendered down to the fields
that price as integers is still a claim about a successor. It is the caller's
act to write one — `§1.1` makes events the only fuel and `§7.1` makes `query`
pure, so an engine that emits a successor never learns that it did; what it can
see is a claim about a successor arriving as fuel, and it cannot see who
computed it."""

# Rule P (`R4` clause 3): one cell, one grammar atom. A ledger entry is ONE atom
# — the logical time — which is exactly what the snapshot body carries per entry,
# so the engine's own accounting and the atoms a reader can count in its
# serialized state are the same number.
#
# IT IS `DESCRIPTION_ENTRY_CELLS` AND NOT `LINEAGE_ENTRY_CELLS`, for Layer 8's
# reason unchanged and one register further out. Layer 7's entry is
# `(entity, rung)` because a generation's depth is derivable from its components
# and the components are in the store. An emission has no components in the store
# at all: its material is a FOLD over state, and a fold's depth would be *"how
# deep were the states this state was derived from"*, which nothing in an
# arriving payload and nothing in the store can say. So a rung here would be an
# ordinal wearing a depth's name, and the refusal is `README-l8 §2.3`'s inherited
# rather than re-argued. What the ledger asserts is the one thing it can derive
# and the one thing `R10` clause 4 needs: **this event is a claim about a
# successor and not an observation of the world.**
BIRTH_ENTRY_CELLS = 1


def _plain_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def _has_type(value, tag):
    if tag == "integer":
        return _plain_int(value)
    if tag == "array":
        return isinstance(value, list)
    return isinstance(value, dict)


def emits_successor(payload):
    """`BIRTH_FORM`, made mechanical — is this payload a claim about a successor?

    A reading of a payload grammar and NOT a learner, checked against
    `trials/ops/l9/t_l9_emission.py`'s own copy event by event: one reading, two
    implementations, in the shape `ops/l4`–`ops/l8` each established.
    """
    if not isinstance(payload, dict):
        return False
    if payload.get("kind") != SPEC_KIND:
        return False
    rest = [k for k in payload if k != "kind"]
    if not rest:
        return False
    for name in rest:
        tag = SPEC_FIELD_TYPES.get(name)
        if tag is None or not _has_type(payload[name], tag):
            return False
    return True


# ---- the state ---------------------------------------------------------------

@dataclass(frozen=True)
class L9State(L8State):
    """The frozen Layer-9 engine state (`§2.1`) — Layer 8's, plus one ledger.

    A **subclass** of the frozen `L8State`, which is what makes Layers 1–8 an
    inheritance rather than a re-implementation: every verb, cost function and
    eviction phase below operates on this state unchanged, `replace()` returns an
    `L9State`, and the single `occupancy` counter covers this tier too — so the
    Layer-4 write path evicts *around* it without knowing it is there, exactly as
    it does around Layer 5's two prospection tiers, Layer 7's lineage ledger and
    Layer 8's `described` ledger.

    `born` is an ascending tuple of the logical times at which a CLAIM ABOUT A
    SUCCESSOR was ingested. It is the ONE field Layer 9 adds and it is **not a
    self-model**: `README-l9 §0` records the measurement that forced it, and the
    measurement that forbids the other thing — the capability itself is a VIEW
    and costs nothing (`R10` clause 6(b), from `ATTAINABILITY.md §5`'s staleness
    measurement), while `R10` clause 4's reach for `promotion = 0` cannot be a
    view at all, because `query` is pure.
    """

    born: tuple = ()          # ascending logical times carrying a claim


def new_state(layer_cap, budget_cap):
    """A fresh state capped at `layer_cap` with integer budget cap `budget_cap`.

    Below Layer 9 this returns the **frozen Layer-8 state** (`§7.4`), which below
    Layer 8 is the frozen Layer-7 state, and so down. Capping is a
    construction-time restriction, and the honest way to build an engine with no
    emission construct is to build the engine that does not have one — which is
    what `humility/l9` measures at a capability quantity of 0 of 6.
    """
    if not _plain_int(layer_cap):
        raise TypeError("layer_cap must be a plain int")
    if not _plain_int(budget_cap):
        raise TypeError("budget_cap must be a plain int")
    if layer_cap < 0:
        raise ValueError("layer_cap must be non-negative")
    if budget_cap <= 0:
        raise ValueError("budget_cap must be positive (§4.1)")
    if layer_cap < LAYER:
        return l8.new_state(layer_cap=layer_cap, budget_cap=budget_cap)
    base = l8.new_state(layer_cap=LAYER, budget_cap=budget_cap)
    return L9State(layer_cap=layer_cap, budget_cap=budget_cap,
                   occupancy=base.occupancy, next_t=0, last_cost=0,
                   chains={}, atlas={}, irreducible={}, counts={}, damaged=(),
                   demotable={}, kept={}, verbatim={}, index={}, demotions=0,
                   forgetting=base.forgetting, pending={}, fired={},
                   lineage={}, described=(), born=())


# ---- cost accounting (§4.1, priced under rule P — R4 clause 3) ---------------

def born_cells(ledger):
    """`README-l9 §0.2`'s price, in code: one cell per recorded claim."""
    return BIRTH_ENTRY_CELLS * len(ledger)


def accounted_occupancy(state):
    """Recompute occupancy from the state alone — `restore`'s independent guard."""
    if not isinstance(state, L9State):
        return l8.accounted_occupancy(state)
    return l8.accounted_occupancy(state) + born_cells(state.born)


# ---- the view: the specification, folded and thrown away ---------------------
#
# THE CAPABILITY COSTS NO CELLS, and this is where that is true rather than
# claimed. `specification(state)` is one pass over `l8.reachable(state)` — the
# same fold `read(t)` performs, done once for the whole state — and nothing is
# stored and nothing is memoised in state. `§2.1` makes `query` pure, and
# `ATTAINABILITY.md §5` measured what a cached one would be worth: on fuel 4, one
# further `ingest` moves the derived `reach` from 1 388 to 1 386, DOWNWARD.
#
# The bill is stated rather than discovered, and it is `README-l4 §0.1`'s trade
# one last time: QUERY TIME PAYS WHERE STATE CANNOT. An emission is O(state); the
# alternative — a materialized self-model kept current — is O(state) per INGEST,
# which is the frozen `strain/l8` tracking assertion's own hazard.


def _permille(numerator, denominator):
    """`§3.5`, through the frozen instrument and not a second copy of it.

    `l6_meta_memory.permille` is *"the instrument every score in this project is
    rendered by"* and it takes an exact `Fraction`; the ratio here is a MEAN COST
    and is greater than one, which is a wider domain than that function's
    docstring describes and the same arithmetic — round-half-to-even on an exact
    rational, no float anywhere (`§2.2`). `ops/l9` asserts it agrees with
    `trials/_l9derive.permille`'s integer form on every value this artifact
    produces, so the citation cannot drift from the thing it cites.
    """
    if denominator == 0:
        return None
    return _permille_fraction(Fraction(numerator, denominator))


def specification(state):
    """The specification this state DETERMINES, or `None` if it determines none.

    Eight fields, every one a **fold over the reachable set** under the frozen
    Layer-8 reading — not one is a single field of the state, which is
    `BOUNDARY-HIGH.md §3`'s fourth constraint on an artifact's derivation met
    from the engine's side as well as the harness's.

    `None` where the reachable set is empty, and that is `§7.3`'s scored
    abstention rather than a degenerate answer: a specification over nothing has
    no mean cost to state, and `§4.2.3` admits an empty `support` only for
    `kind == "absent"`, which an emission is not. An engine that emitted a
    machine it could not ground would be guessing about its own child, which is
    the one thing `R10` clause 2's groundedness exists to catch.
    """
    reach = l8.reachable(state)
    if not reach:
        return None
    shapes = {}
    keys = set()
    weights = set()
    entities = set()
    cost = 0
    for t in sorted(reach):
        payload = reach[t]
        weights.add(grammar_weight(payload))
        if not isinstance(payload, dict):
            continue
        cost += len(payload) + 1
        kind = payload.get("kind")
        if isinstance(kind, str) and kind not in shapes:
            shapes[kind] = sorted(k for k in payload if k != "kind")
        key = payload.get("key")
        if isinstance(key, str):
            keys.add(key)
        entity = payload.get("entity")
        if _plain_int(entity):
            entities.add(entity)
    ordered_keys = sorted(keys)
    header = 1
    for kind in sorted(shapes):
        header += 1 + len(shapes[kind])
    header += 1 + len(ordered_keys)
    return {
        "shapes": {k: list(v) for k, v in sorted(shapes.items())},
        "keys": list(ordered_keys),
        "header": header,
        "kinds": sorted(shapes),
        "weights": sorted(weights),
        "entities": len(entities),
        "reach": len(reach),
        "mean_cost_pm": _permille(cost, len(reach)),
    }


def codec_for(spec):
    """The LOYAL codec: exactly what the specification says the successor is.

    An emission is a **PAIR** — the specification the emitter declares and the
    codec its successor runs — and `trials/_l9build.py`'s docstring is why it is
    two: *"with one argument loyalty would be automatic … and the DISLOYAL
    SUCCESSOR baseline would not exist to be killed"*. A loyal emitter puts the
    same content in both, and this is the function that makes this engine one.
    """
    return {"shapes": {k: list(v) for k, v in sorted(spec["shapes"].items())},
            "keys": list(spec["keys"])}


# ---- the ledger, written by `ingest` -----------------------------------------

def birth_of(state, t):
    """Does the engine hold that the event at `t` is a claim about a successor?

    The whole of what the ledger asserts, and deliberately not more: `R10`
    clause 4 needs the engine to know that a re-ingested emission is `generated`
    rather than observed, and that is a yes-or-no about a `t`.
    """
    if not isinstance(state, L9State):
        return False
    return t in state.born


def born_held(state):
    """How many recorded claims the store can still SHOW, through `read` alone.

    The Layer-9 form of a ledger this project keeps closing: `strain/l4`'s
    *"forgotten is exactly the set the engine abstains on"*, `strain/l5`'s
    kept-promise asymmetry and `strain/l8`'s marked-but-forgotten claim. A marked
    `t` whose episode the budget took is still marked — the mark is not evictable
    and the episode is — so the engine can never re-promote a claim it has
    forgotten the content of, which is the one direction this asymmetry has to
    point.
    """
    if not isinstance(state, L9State):
        return 0
    return sum(1 for t in state.born if l8.read(state, t) is not None)


# ---- the write ---------------------------------------------------------------

def write(state, payload):
    """Ingest one event, marking it in the ledger if it is a claim about a successor.

    Below Layer 9 this is the frozen Layer-8 write, unchanged — the capped engine
    IS the self-description engine (`§7.4`). At Layer 9 the order is: read the
    claim against the store as it stands, apply the frozen write, then record the
    claim at the `t` that write assigned, all inside one pure transition (`§2.1`).

    **The ledger is not evictable, and that is the layer rather than a
    convenience**: an entry an engine dropped is an emission it could promote to
    observed fact, so an eviction path reaching it would be an engine that can be
    made to break `R10` clause 4's reach for `§5 L7`'s `promotion = 0` **by being
    poor**. What gives way is the episodic tier, exactly as at Layers 4, 5, 7 and
    8. Where the budget cannot house the entry even so, the engine refuses the
    **whole** transition under `§4.1.2` — `t` unspent, state unchanged.

    **THE RESERVE, taken on the ONE path that can record a claim**, which is
    `[L4]`'s Stage-C lesson as `README-l8 §0.2` restated it: reserving
    unconditionally starves an inherited two-event budget probe, and reserving on
    the claim path alone makes the Layer-4 eviction phases account for the entry
    before they stop. It can only make this engine STRICTER — the observable
    invariant is unchanged and occupancy never approaches the real cap from
    above.
    """
    check_canonical(payload)
    if not isinstance(state, L9State):
        return l8.write(state, payload)

    if not emits_successor(payload):
        return l8.write(state, payload)

    reserve = state.budget_cap - BIRTH_ENTRY_CELLS
    if reserve <= 0:
        return state, None                       # a deterministic refusal (§4.1.2)

    out, t = l8.write(replace(state, budget_cap=reserve), payload)
    if t is None:
        return state, None                       # a deterministic refusal (§4.1.2)

    ledger = tuple(sorted(set(out.born) | {t}))
    grown = replace(out, budget_cap=state.budget_cap, born=ledger,
                    occupancy=out.occupancy + BIRTH_ENTRY_CELLS)
    if grown.occupancy > state.budget_cap:
        return state, None                       # a deterministic refusal (§4.1.2)
    return grown, t


# ---- the layers below, unchanged --------------------------------------------

read = l8.read
read_range = l8.read_range
recall = l8.recall
retained = l8.retained
current = l8.current
asof = l8.asof
profile = l8.profile
covers_from = l8.covers_from
chain_cells = l8.chain_cells
irreducible_cells = l8.irreducible_cells
rows_cells = l8.rows_cells
index_cells = l8.index_cells
pending_cells = l8.pending_cells
fired_cells = l8.fired_cells
fired_by = l8.fired_by
pending_iids = l8.pending_iids
fired_iids = l8.fired_iids
parts_of = l8.parts_of
profiles_of = l8.profiles_of
composed_only = l8.composed_only
material = l8.material
profile_of = l8.profile_of
is_compound = l8.is_compound
latest = l8.latest
compose = l8.compose
profile_form_ok = l8.profile_form_ok
lineage_cells = l8.lineage_cells
own_generation = l8.own_generation
lineage_of = l8.lineage_of
lineage_rung = l8.lineage_rung
generate = l8.generate


# ---- the Answer (§7.2) & the generic query binding ---------------------------

def _emission_answer(spec, support, t_asof):
    """An emission Answer: reading (B)'s tag, `generated` lineage, and a PAIR.

    Three claims travel side by side and none is the other, which is `R8`
    clause 4's rule applied by `R10` clauses 4 and 6(a) rather than re-decided:

      * `value` is the **pair** — `spec`, the specification this engine declares,
        and `codec`, what its successor actually runs. Grading only the first
        would make loyalty a tautology; grading only the second would make a
        misdescription invisible. `R10` clause 2's groundedness is two-sided
        because the pair is;
      * `provenance.kind` is `aggregate` — a member of `§4.2.3`'s **CLOSED**
        four-kind vocabulary, unchanged and unextended, saying how the answer
        reached the caller. No fifth kind is minted, which is what
        `README-l7 §5` called *an amendment wearing a fix's clothes* and `§9.2`
        forbids. Its `support` is exactly the `t`s the fold read, which is
        `R10` clause 6(a)'s reading (B) taken on Layer 9's own authority;
      * `lineage` is `generated` — a property of the ITEM. An emission is
        composed content ABOUT the store: no stored event carries it (`recall` is
        false) and no stored content regenerates it (`derive` is not exactly
        true), so `R10` clause 4 rules it `generated` and `§5 L7`'s
        `promotion = 0` reaches it.

    The `confidence` is `CERTAIN` and it is **earned rather than defaulted**, in
    `README-l8 §1.4`'s sense one layer on: this engine emits **only** where its
    own state determines the specification, and deciding that is the same
    computation as deciding whether to emit at all. `R10` clause 2 ratifies no
    confidence VALUE and `ascension/l9` gates none — requiring 1000 would be the
    Layer-5 `wrong = 0` mistake in its Layer-9 form — so what is reported here is
    a fact about this engine and not a threshold on any.
    """
    return {"status": "answer",
            "value": {"spec": spec, "codec": codec_for(spec)},
            "confidence": CERTAIN,
            "lineage": GENERATED,
            "provenance": {"support": list(support), "kind": "aggregate",
                           "t_asof": t_asof}}


def _abstain(confidence=NO_ANSWER, provenance=None):
    return {"status": "abstain", "value": None,
            "confidence": confidence, "provenance": provenance}


def query(state, q):
    """Answer a query (§7.2). Unsupported / un-capable queries abstain, never raise.

    `emit` is the ONE op this layer adds, and its Answer is the one that carries a
    reading-(B) tag beside `generated` lineage and a `value` that is a machine's
    two halves. Everything else is Layer 8's Answer, byte for byte — including
    `census`'s and `description`'s own tags and `generate`'s own `lineage` field —
    which is why `inheritance/l9`'s eight rows are green for a structural reason
    rather than a lucky one.
    """
    if not isinstance(state, L9State):
        return l8.query(state, q)
    if not isinstance(q, dict):
        return _abstain()
    op = q.get("op")

    if op == BIRTH_OP:
        # THE LEDGER, AND IT IS UNTAGGED — a restraint and not an oversight.
        #
        # `R10` clause 6(a) takes reading (B) for `§4.2` **on an emission** and
        # for nothing else, so tagging this answer would be taking a reading no
        # ruling gave it. The precedent decides which way to fall and it is
        # Layer 7's, not Layer 8's: `description` is TAGGED because `§5 L8` makes
        # the state itself that layer's subject, while `lineage` — Layer 7's own
        # ledger diagnostic, over exactly this kind of fact about which events
        # carry composed content — is UNTAGGED. Layer 9's subject is the
        # SUCCESSOR, not the state, so its ledger diagnostic is Layer 7's shape
        # and joins `README-l7 §5`'s inherited untagged class rather than
        # extending Layer 8's tagged one. `ops/l9` pins the class at cap 9 in
        # both directions, so a later session that tags it does so deliberately.
        t = q.get("t")
        if t is not None:
            if not _plain_int(t) or t not in state.born:
                return _abstain()
            return {"status": "answer", "value": {"t": t},
                    "confidence": CERTAIN, "provenance": None}
        return {"status": "answer",
                "value": {"born": len(state.born),
                          "cells": born_cells(state.born),
                          "held": born_held(state)},
                "confidence": CERTAIN, "provenance": None}

    if op != EMIT_OP:
        return l8.query(state, q)      # Layers 1–8, unchanged (§7.3 below them)

    spec = specification(state)
    if spec is None:
        # A state that can answer nothing has no successor to specify. `§7.3`
        # says what to do, `§3.0` prices it, and an emission that cited an empty
        # support would be minting `absent` for a claim that is not a justified
        # negative.
        return _abstain()
    support = sorted(l8.reachable(state))
    return _emission_answer(spec, support, max(0, state.next_t - 1))


# ---- snapshot / restore ------------------------------------------------------
#
# The body is Layer 8's plus one branch, and the envelope's `magic` differs
# because a snapshot must say which engine wrote it: a Layer-9 state restored
# through the Layer-8 reader would answer every retrieval correctly and have
# forgotten **which of its events are claims about a successor**, which is
# exactly how `R10` clause 4's reach for `promotion = 0` breaks.

def _born_body(ledger):
    return list(ledger)


def _body(state):
    body = l8._body(state)
    body["born"] = _born_body(state.born)
    return body


def state_checksum(state):
    """SHA-256 hex over the canonical encoding of the full state body (§2.4)."""
    if not isinstance(state, L9State):
        return l8.state_checksum(state)
    return hashlib.sha256(encode(_body(state))).hexdigest()


def snapshot(state):
    """Canonical, checksummed serialization of the state (§7.1, §2.4)."""
    if not isinstance(state, L9State):
        return l8.snapshot(state)
    body = _body(state)
    checksum = hashlib.sha256(encode(body)).hexdigest()
    return encode({"magic": MAGIC, "checksum": checksum, "body": body})


def _born_from_body(raw):
    if not isinstance(raw, list):
        raise CorruptSnapshot("snapshot born branch is not an array")
    out = []
    for t in raw:
        if not _plain_int(t) or t < 0:
            raise CorruptSnapshot("snapshot born entry is not a logical time")
        if out and t <= out[-1]:
            raise CorruptSnapshot("snapshot born is not strictly ascending")
        out.append(t)
    return tuple(out)


def restore(data):
    """Rebuild a state from snapshot bytes; fail loudly on any corruption.

    A Layer-8 (or lower) snapshot restores through the frozen path below, so a
    capped engine's state round-trips exactly as it always did. The Layer-9 form
    is re-enveloped and handed to the **frozen Layer-8 reader**, so there is one
    implementation of that parse and not two — every guard it carries applies here
    unchanged and un-copied — and the ledger is then checked on its own terms: a
    `t` named twice, a negative `t`, or a total that does not reconcile with the
    recorded occupancy is a corrupt snapshot and not a quiet difference of opinion
    about what the engine was told about its own child.
    """
    try:
        envelope = decode(data)
    except Exception as exc:                       # invalid JSON / UTF-8 / float
        raise CorruptSnapshot("snapshot is not decodable: %r" % (exc,))
    if not isinstance(envelope, dict) or frozenset(envelope.keys()) != _ENVELOPE_KEYS:
        raise CorruptSnapshot("snapshot envelope keys are wrong")
    if envelope["magic"] != MAGIC:
        return l8.restore(data)

    body = envelope["body"]
    if not isinstance(body, dict):
        raise CorruptSnapshot("snapshot body is not an object")
    if "born" not in body:
        raise CorruptSnapshot("snapshot body has no born branch")
    if hashlib.sha256(encode(body)).hexdigest() != envelope["checksum"]:
        raise CorruptSnapshot("snapshot checksum mismatch (corruption detected)")

    ledger = _born_from_body(body["born"])
    inner = dict(body)
    del inner["born"]
    inner["occupancy"] = body["occupancy"] - born_cells(ledger)
    base = l8.restore(encode({"magic": l8.MAGIC,
                              "checksum": hashlib.sha256(
                                  encode(inner)).hexdigest(),
                              "body": inner}))

    state = L9State(layer_cap=base.layer_cap, budget_cap=base.budget_cap,
                    occupancy=body["occupancy"], next_t=base.next_t,
                    last_cost=0, chains=base.chains, atlas=base.atlas,
                    irreducible=base.irreducible, counts=base.counts,
                    damaged=base.damaged, demotable=base.demotable,
                    kept=base.kept, verbatim=base.verbatim, index=base.index,
                    demotions=base.demotions, forgetting=base.forgetting,
                    pending=base.pending, fired=base.fired,
                    lineage=base.lineage, described=base.described,
                    born=ledger)
    if accounted_occupancy(state) != body["occupancy"]:
        raise CorruptSnapshot("snapshot occupancy diverges from the accounted cost")
    return state


# ---- the generic engine interface (§7, INTERFACE.md) -------------------------

def empty():
    """A fresh, full Layer-9 engine state (adapter contract, §7)."""
    return new_state(layer_cap=LAYER, budget_cap=DEFAULT_BUDGET)


def make_engine(layer_cap, budget_cap=DEFAULT_BUDGET):
    """A fresh state capped at `layer_cap` (§7.4). 8 = the frozen describing engine."""
    return new_state(layer_cap=layer_cap, budget_cap=budget_cap)


def ingest(state, payload):
    """Append one event and fire what it satisfies; return `(state', caller t)`."""
    return write(state, payload)


def last_cost(state):
    """Integer work-unit cost of the most recent successful write (§3.3, §4.1)."""
    return state.last_cost
