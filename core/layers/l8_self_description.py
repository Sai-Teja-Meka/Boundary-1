"""core/layers/l8_self_description.py — Layer 8: Self-description (from state).

Layers 1–7 answer about the **stream**. `read` returns an event, `recall` a
stored episode, `current` and `asof` an asserted value, `count` a per-kind
ingestion counter, `profile` an entity's chain, `fired` a promise kept,
`generate` a composed item. Every one of those takes the state as its **medium**
and returns a fact about what the caller wrote.

Layer 8 is the first capability whose **subject** is the state itself: `§5 L8` is
*"introspection answered FROM STATE via the ordinary query interface"*. The gate
is `BOUNDARY-RULINGS.md R9` clause 2 — `introspective coverage ≥ 450`,
`self-description F ≥ 650`, `groundedness = 1000`, `tagging = 1000`, `B = 1000`,
and a humility ceiling of `≤ 10 of 74` stated over a capability quantity and never
over `F` — bound by clause 1 to `corpora/l8describe` **at its declared substrate
configuration** (`budget_cap = raw_cells // 3 = 5313`). The design record is
`core/layers/README-l8.md`.

Pure, integer-only (`§2`), built entirely on the frozen Layer-1…7 primitives; it
edits none of them (`§9.2`). Below `layer_cap = 8` the state IS the frozen
Layer-7 state and every verb delegates to it, so `make_engine(7)` is not an
imitation of the generation engine — it is the generation engine (`§7.4`), and
`humility/l8` measures it at a capability quantity of **0 of 74**.

## Introspection is a `query` op, not a fourth verb

`BOUNDARY-HIGH.md §5.2` RATIFIES it, for the fourth time by the same argument
after `intend` (`R6` clause 2) and `generate` (`R8` clause 2): `§7.1` declares
**three** operations and `§1.1` says events are the only fuel. So Layer 8 adds no
verb — it adds a **class of query it can answer**, and `§7.3` governs the class it
cannot. *The verb is not the vocabulary*, which is also why a capped engine's 0 is
arithmetic rather than a margin.

## The shape the layer demands: a VIEW for the capability, a LEDGER for the clause

Two precedents stood before this one, and Layer 8 turns out to need both halves,
for two different clauses:

* **`README-l6 §0` — Layer 6 added NO field**, because `§5.1 L6` says confidence
  comes *"from existing state"* and a stored confidence would be a claim about
  evidence that had moved on without it. **The self-description is that shape.**
  Every quantity in the declared class is a fold over state the engine already
  pays for — the row tiers, the interval table, the per-kind counters, the
  aggregated forgetting record — recomputed on every read and thrown away. It
  costs **zero cells**, and it must: a stored census would be a claim about a
  state the engine has since left, which is the sin `strain/l8`'s third trial
  measures.
* **`README-l7 §0` — Layer 7 added ONE field**, because `§7.1` makes `query`
  **pure**, so an engine cannot record what it **answered**, only what it
  **received**. **`R9` clause 5 lands the same argument here**: a
  self-description IS `generated` for promotion purposes, so `§5 L7`'s
  `promotion = 0` reaches a re-ingested one, and the marker has to be written by
  `ingest` in engine state keyed by `t` (never in the payload — `§1.4`, *"the
  engine adds nothing to an event but its `t`"*).

So `L8State` adds exactly one field and it is **not a self-model**: it is a
record of what the CALLER wrote back. `ATTAINABILITY.md §3.3` disclaimed
operational bookkeeping *"for a self-model"* and was right to — the describing
costs nothing. What that section did not price is this ledger, and
`README-l8 §0.2` discloses the departure under `R6` clause 3 with its measured
cost: **0 cells on the binding artifact**, whose stream carries no self-descriptive
payload at all, and ONE cell per re-ingested description elsewhere.

## What the ledger can know, stated as an UPPER BOUND

At `ingest` the engine sees a payload arrive and must decide whether it is a
claim about its own state. It cannot ask itself what it answered. What it can
read is the payload, under `DESCRIPTION_FORM` below — a DECLARED READING in the
shape `ASSERTION_FORMS` (L4), `INTENTION_FORM` (L5), `SET_ONCE_KEYS` (L6) and
`COMPOSITION_FORM` (L7) already have.

**It cannot verify authorship and does not pretend to.** A census-shaped payload
somebody else wrote is marked exactly as one this engine emitted, because nothing
in a claim about a store says who computed it. That is the conservative side, and
it is the only side available: a coincidence marks a foreign claim as generated,
which can only make this engine **refuse to promote** and never promote wrongly
— the shape `README-l7 §0`'s two signatures took one layer down and
`README-l6 §4`'s `damaged`-aware `d + 1` took two.

The complementary half is stated in `README-l8 §2.2` and measured by
`ops/l8/t_l8_composition.py`: **no frozen corpus carries a census-shaped
payload**, so the reading marks nothing anywhere in the existing stock and the
ledger is empty on every replay but a fixture's. A corpus frozen later that did
carry one goes red there rather than surfacing as a drifted anchor hash.

## What Layer 8 does NOT change

`read`, `read_range`, `recall`, `current`, `asof`, `profile`, `count`, `fired`,
`forgetting`, `lineage` and `generate` are the frozen Layer-7 answers, byte for
byte, including their `confidence` and their `provenance` — which is why
`inheritance/l8`'s seven rows are green for a structural reason and not a lucky
one, and why `anchors/l8.json` can pin a NEGATIVE against `anchors/l7.json`'s own
frozen figures on every stream with no self-description in it.

**The six untagged diagnostics stay untagged, and the reason is a finding rather
than an omission.** `R9` clause 4 makes reading (B) *available* to
`consolidation`, `count`, `profile`, `prospection`, `calibration` and `lineage`
and orders it for none. This engine tags the class `§5 L8` makes its subject and
no more, because for at least one of the six reading (B) has **no honest
material**: `count` answers off a per-kind counter `§5 L4` never decrements, so
the `t`s that warrant it include events the state cannot produce, and citing the
reachable ones instead would be claiming a fold it did not perform.
`README-l8 §5` states it as the seam Layer 9 inherits.
"""

import hashlib
from dataclasses import dataclass, replace

from core.serialize import encode, decode, check_canonical
from core.layers import l7_generation as l7
from core.layers import l6_meta_memory as l6
from core.layers.l7_generation import (
    L7State, CorruptSnapshot,
    OBSERVED, GENERATED, LINEAGE_VOCAB, LINEAGE_ENTRY_CELLS,
    COMPOSITION_FORM, PROFILE_FORM, PART_KIND, PROFILE_KIND,
    own_generation, lineage_rung, lineage_of, lineage_cells, generate,
    SET_ONCE_KEYS, permille, confidence_for, claimants, CERTAIN, NO_ANSWER,
)
from core.layers.l4_consolidation import row_payload, rebuild
from core.layers.l3_forgetting import grammar_weight

LAYER = 8

# The same generous default as Layers 1–7, so cross-layer reasoning stays simple.
# `§5 L8` states no footprint clause and `R9` creates none; the gate replays at
# the artifact's DECLARED substrate configuration instead (`R9` clause 1).
DEFAULT_BUDGET = 1_000_000_000

MAGIC = "boundary1-l8-snapshot"
_ENVELOPE_KEYS = frozenset({"magic", "checksum", "body"})


# ---- the declared census vocabulary ------------------------------------------
#
# `corpora/l8describe` speaks ONE query shape and it is a `query` op:
#
#     {"op": "census", "of": <subject>, ...}
#
# The subjects below are the artifact's declared class, and the engine answers
# them from its own state or abstains under `§7.3`. Nothing here is a gate: the
# five ratified numbers live in `trials/_l8tasks.py` where `R9`'s Enforcement puts
# them, and this module never sees one.

CENSUS_OP = "census"
DESCRIPTION_OP = "description"

REACH_SUBJECTS = ("reach", "kind", "weight", "key", "chain", "pairs",
                  "entity_pairs")
LOSS_SUBJECTS = ("lost", "lost_kind", "lost_at", "lost_weight",
                 "lost_weight_at")
CENSUS_SUBJECTS = REACH_SUBJECTS + LOSS_SUBJECTS

# Where a subject's own predicate fixes WHICH reachable events the fold reads.
# `R9` clause 4's reading (B) cites exactly those; everything else folds the whole
# reachable set and cites it. `_l8score.support_material` checks the sandwich
# `touched ⊆ support ⊆ reachable` from the other side, and its docstring records
# why the harness bounds rather than fixes it.
PREDICATED_SUBJECTS = ("kind", "weight", "key", "entity_pairs", "lost_kind")


# ---- the declared reading: what a self-descriptive PAYLOAD looks like ---------

DESCRIPTION_KIND = "census"

DESCRIPTION_FORM = """A payload is a SELF-DESCRIPTIVE CLAIM iff it is an object
whose `kind` is `census`, whose `of` names a declared census subject, whose
`value` is a plain integer, and whose remaining fields are exactly the subject
fields that census subject takes. It is the caller's act to write one — `§1.1`
makes events the only fuel and `§7.1` makes `query` pure, so an engine that
answers a census never learns that it did; what it can see is a claim about a
store arriving as fuel, and it cannot see who computed it."""

# The subject fields each census subject takes, so a claim's shape is checked
# against the op it names rather than against a bag of keys.
#
# ONE RENAMING, and it is a fact about the frozen grammar rather than a taste:
# the `kind` and `lost_kind` subjects take a grammar kind, and `kind` is the
# discriminator every payload in this project already carries — `row_shape` reads
# it, `ASSERTION_FORMS` is keyed on it, and a claim that reused it would be a
# claim about a kind that had stopped saying it was a claim. So a claim names
# that subject **`of_kind`**, and the collision is recorded here rather than
# discovered by the first caller who writes one.
DESCRIPTION_FIELDS = {
    "reach": (),
    "kind": ("of_kind",),
    "weight": ("w",),
    "key": ("key",),
    "chain": ("min",),
    "pairs": (),
    "entity_pairs": ("entity",),
    "lost": (),
    "lost_kind": ("of_kind",),
    "lost_at": ("bucket",),
    "lost_weight": ("w",),
    "lost_weight_at": ("w", "bucket"),
}

# Rule P (`R4` clause 3): one cell, one grammar atom. A ledger entry is ONE atom
# — the logical time — which is exactly what the snapshot body carries per entry,
# so the engine's own accounting and the atoms a reader can count in its
# serialized state are the same number.
#
# IT IS HALF OF `LINEAGE_ENTRY_CELLS`, AND THE MISSING HALF IS A CLAIM THIS
# ENGINE DECLINES TO MAKE. Layer 7's entry is `(entity, rung)` because a
# generation's depth is derivable: a compound's rung is one more than its deepest
# generated component, and the components are in the store. A self-description
# has no components. Its depth would be *"how deep were the descriptions this one
# described"*, and nothing in an arriving payload or in the store says which
# claims a claim read — so a rung here would be an ordinal wearing a depth's
# name, and `README-l8 §2.3` records the refusal. What the ledger asserts is the
# one thing it can derive and the one thing `R9` clause 5 needs: **this event is
# a claim about a store and not an observation of the world.**
DESCRIPTION_ENTRY_CELLS = 1


def _plain_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def describes_state(payload):
    """`DESCRIPTION_FORM`, made mechanical — is this payload a claim about a store?

    A reading of a payload grammar and NOT a learner, checked against
    `trials/ops/l8/t_l8_composition.py`'s own copy event by event: one reading,
    two implementations, in the shape `ops/l4`–`ops/l7` each established.
    """
    if not isinstance(payload, dict):
        return False
    if payload.get("kind") != DESCRIPTION_KIND:
        return False
    of = payload.get("of")
    if of not in DESCRIPTION_FIELDS:
        return False
    if not _plain_int(payload.get("value")):
        return False
    want = ("kind", "of", "value") + DESCRIPTION_FIELDS[of]
    return tuple(sorted(payload.keys())) == tuple(sorted(want))


# ---- the state ---------------------------------------------------------------

@dataclass(frozen=True)
class L8State(L7State):
    """The frozen Layer-8 engine state (`§2.1`) — Layer 7's, plus one ledger.

    A **subclass** of the frozen `L7State`, which is what makes Layers 1–7 an
    inheritance rather than a re-implementation: every verb, cost function and
    eviction phase below operates on this state unchanged, `replace()` returns an
    `L8State`, and the single `occupancy` counter covers this tier too — so the
    Layer-4 write path evicts *around* it without knowing it is there, exactly as
    it does around Layer 5's two prospection tiers and Layer 7's lineage ledger.

    `described` is an ascending tuple of the logical times at which a
    SELF-DESCRIPTIVE CLAIM was ingested. It is the ONE field Layer 8 adds, and
    `README-l8 §0.2` records the measurement that forced it: the capability
    itself is a view and costs nothing, while `R9` clause 5's reach for
    `promotion = 0` cannot be a view at all, because `query` is pure.
    """

    described: tuple = ()     # ascending logical times carrying a claim


def new_state(layer_cap, budget_cap):
    """A fresh state capped at `layer_cap` with integer budget cap `budget_cap`.

    Below Layer 8 this returns the **frozen Layer-7 state** (`§7.4`), which below
    Layer 7 is the frozen Layer-6 state, and so down. Capping is a
    construction-time restriction, and the honest way to build an engine with no
    introspective construct is to build the engine that does not have one — which
    is what `humility/l8` measures at a capability quantity of 0 of 74.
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
        return l7.new_state(layer_cap=layer_cap, budget_cap=budget_cap)
    base = l7.new_state(layer_cap=LAYER, budget_cap=budget_cap)
    return L8State(layer_cap=layer_cap, budget_cap=budget_cap,
                   occupancy=base.occupancy, next_t=0, last_cost=0,
                   chains={}, atlas={}, irreducible={}, counts={}, damaged=(),
                   demotable={}, kept={}, verbatim={}, index={}, demotions=0,
                   forgetting=base.forgetting, pending={}, fired={},
                   lineage={}, described=())


# ---- cost accounting (§4.1, priced under rule P — R4 clause 3) ---------------

def described_cells(ledger):
    """`README-l8 §0.2`'s price, in code: one cell per recorded claim."""
    return DESCRIPTION_ENTRY_CELLS * len(ledger)


def accounted_occupancy(state):
    """Recompute occupancy from the state alone — `restore`'s independent guard."""
    if not isinstance(state, L8State):
        return l7.accounted_occupancy(state)
    return l7.accounted_occupancy(state) + described_cells(state.described)


# ---- the view: the reachable set, and the folds over it ----------------------
#
# THE CAPABILITY COSTS NO CELLS, and this is where that is true rather than
# claimed. `reachable(state)` is the same fold `read(t)` performs, done once for
# the whole state instead of once per `t`: the row tiers carry their own `t` in
# the row's first column, the interval table carries one per stamped assertion,
# and `verbatim` carries the payloads no shape could express. Nothing is stored
# and nothing is memoised in state — `§2.1` makes `query` pure, and a cached
# census would be `strain/l8`'s third trial waiting to happen.
#
# The bill is stated rather than discovered, and it is `README-l4 §0.1`'s trade
# one more time: QUERY TIME PAYS WHERE STATE CANNOT. A census is O(state) and the
# whole 74-query battery is 74 such folds; the alternative — an index from
# subject to answer — is state, and state is what `§4.1` budgets.


def reachable(state):
    """`{t: payload}` for every logical time this state can still answer.

    The three tiers in the order a state may carry them, and the payload rebuilt
    from the engine's OWN state rather than taken from any stream:

      * **row tiers** (`kept` / `demotable`) — an episode stored under the
        Layer-4 row codec, rebuilt by `row_payload`;
      * **`verbatim`** — the payloads no row shape could express;
      * **the interval table** (`chains`) — an assertion the engine consolidated,
        rebuilt through the atlas by `rebuild`. A key whose inversion died
        (`atlas[key] is None`) contributes nothing, which is exactly what
        `read(t)` does with it: `README-l4`'s FOLD ONLY WHAT INVERTS, read from
        the other end.

    `ops/l8/t_l8_composition.py` asserts this agrees with the engine's own
    `read(t)` verb at every logical time, and with `trials/_l8derive.py`'s
    independent reading of the snapshot — one reading, three implementations, and
    the third belongs to the harness rather than to this engine.
    """
    out = {}
    for tier in (state.kept, state.demotable):
        for shape, group in tier.items():
            if shape is None:
                continue
            for t, values in group.items():
                out[t] = row_payload(shape, values)
    for t, payload in state.verbatim.items():
        out[t] = payload
    for key, per in state.chains.items():
        kind = state.atlas.get(key)
        if kind is None:
            continue
        for entity, chain in per.items():
            for t, val in chain.items():
                built = rebuild(kind, entity, key, val)
                if built is not None:
                    out[t] = built
    return out


def chain_lengths(reach):
    """`{(entity, key): visible assertions}` over the reachable set."""
    lengths = {}
    for payload in reach.values():
        if payload.get("kind") != "attr":
            continue
        pair = (payload.get("entity"), payload.get("key"))
        lengths[pair] = lengths.get(pair, 0) + 1
    return lengths


def weight_alphabet(reach):
    """The grammar weights this state can still SEE, recovered from itself.

    Not a declared constant and not the artifact's table: the engine reads the
    alphabet off its own reachable payloads, which is what makes the census a
    self-description rather than a lookup against something handed to it.
    """
    return tuple(sorted({grammar_weight(p) for p in reach.values()}))


# ---- the forced class: what the aggregated record fixes, and what it bounds ---

def compositions(count, mass, weights):
    """Every non-negative composition of `count` items of total weight `mass`.

    The aggregated forgetting record keeps `(count, mass)` per `t`-range and
    nothing else (`README-l3 §0.3`), so *"how many of the events you lost carried
    weight `w`?"* is

        Σ xᵢ = count        Σ wᵢ · xᵢ = mass        xᵢ ≥ 0

    — as many unknowns as the alphabet has weights against exactly two equations.
    With two weights it is always uniquely solvable; with three it is solvable for
    some `(count, mass)` and not for others, and that gap is the FORCING REGION
    `R9` clause 1's evidence measures at 13 buckets of which one is determined.

    It is `humility/l4/IMPOSSIBILITY.md §3`'s pigeonhole — *thousands of distinct
    evicted payloads mapping into an aggregate record of at most 35 integer cells*
    — asked from the inside, by the engine that owns the record. Integers only
    (`§2.2`), enumerated rather than solved in closed form because the alphabet is
    small and an enumeration is the same computation for an alphabet of any size.
    """
    weights = list(weights)
    if count < 0 or mass < 0 or not weights:
        return []
    found = []

    def walk(index, left_count, left_mass, taken):
        if index == len(weights) - 1:
            w = weights[index]
            if left_count >= 0 and w * left_count == left_mass:
                found.append(tuple(taken) + (left_count,))
            return
        w = weights[index]
        for x in range(left_count + 1):
            rest = left_mass - w * x
            if rest < 0:
                break
            walk(index + 1, left_count - x, rest, taken + [x])

    walk(0, count, mass, [])
    return found


def _bucket_pair(state, bucket):
    """`(count, mass)` for one forgetting-record bucket, or `None`."""
    record = state.forgetting
    if not _plain_int(bucket) or not 0 <= bucket < len(record.buckets):
        return None
    return tuple(record.buckets[bucket])


def _bucket_span(state, bucket):
    """The `[t0, t1)` a forgetting-record bucket covers, or `None`."""
    record = state.forgetting
    if not _plain_int(bucket) or not 0 <= bucket < len(record.buckets):
        return None
    return (bucket * record.width, (bucket + 1) * record.width)


def bounds_lost_weight(state, alphabet, w, bucket=None):
    """What the STATE fixes about `lost_weight(w)`: a point, or a set.

    A singleton means the state DETERMINES the answer and `§5 L8` says answer it;
    anything larger means the state only BOUNDS it, and an engine that answered
    would be **guessing about itself** — which is the one thing `groundedness`
    exists to catch and the one place `F` cannot see the difference.
    """
    if w not in alphabet:
        return None
    if bucket is None:
        record = state.forgetting
        count, mass = record.count, record.mass
    else:
        pair = _bucket_pair(state, bucket)
        if pair is None:
            return None
        count, mass = pair
    index = list(alphabet).index(w)
    return sorted({combo[index] for combo in compositions(count, mass, alphabet)})


# ---- the census --------------------------------------------------------------

class _View(object):
    """One pure reading of a state, built per query and thrown away.

    It is not state and it is never stored: `§2.1` makes `query` pure, and
    `README-l6 §0`'s reason for adding no field is exactly the reason a census
    may not be cached — a stored census is a claim about a state the engine has
    since left.
    """

    __slots__ = ("state", "reach", "lengths", "alphabet", "keys", "entities",
                 "t_asof", "all_t")

    def __init__(self, state):
        self.state = state
        self.reach = reachable(state)
        self.lengths = chain_lengths(self.reach)
        self.alphabet = weight_alphabet(self.reach)
        self.keys = tuple(sorted({k for (_e, k) in self.lengths}))
        self.entities = tuple(sorted({e for (e, _k) in self.lengths}))
        self.t_asof = max(0, state.next_t - 1)
        self.all_t = sorted(self.reach)

    def fold(self, predicate):
        touched = sorted(t for t, p in self.reach.items() if predicate(p))
        return len(touched), touched


def census(state, q):
    """`(value, touched)` for one declared census query, or `None` to abstain.

    Every branch is a fold over the state and every abstention is the same
    sentence said in a different vocabulary: **the state does not determine it**.
    A subject outside the engine's own recovered vocabulary is not a low score
    and not an exception (`§7.3`) — it is a question about something this state
    has never seen, and `§3.0` pays a correct abstention 1000.
    """
    of = q.get("of")
    if of not in CENSUS_SUBJECTS:
        return None
    view = _View(state)

    if of == "reach":
        return (len(view.reach), view.all_t)

    if of == "kind":
        kind = q.get("kind")
        if kind not in state.counts:
            return None
        return view.fold(lambda p: p.get("kind") == kind)

    if of == "weight":
        w = q.get("w")
        if w not in view.alphabet:
            return None
        return view.fold(lambda p: grammar_weight(p) == w)

    if of == "key":
        key = q.get("key")
        if key not in view.keys:
            return None
        return view.fold(lambda p: p.get("key") == key)

    if of == "chain":
        minimum = q.get("min")
        if not _plain_int(minimum):
            return None
        if not view.lengths or minimum > max(view.lengths.values()):
            return None
        pairs = frozenset(pair for pair, n in view.lengths.items()
                          if n >= minimum)
        touched = sorted(t for t, p in view.reach.items()
                         if (p.get("entity"), p.get("key")) in pairs)
        return (len(pairs), touched)

    if of == "pairs":
        _n, touched = view.fold(lambda p: p.get("kind") == "attr")
        return (len(view.lengths), touched)

    if of == "entity_pairs":
        entity = q.get("entity")
        if entity not in view.entities:
            return None
        n = sum(1 for (e, _k) in view.lengths if e == entity)
        touched = sorted(t for t, p in view.reach.items()
                         if p.get("entity") == entity)
        return (n, touched)

    if of == "lost":
        return (state.forgetting.count, view.all_t)

    if of == "lost_kind":
        kind = q.get("kind")
        if kind not in state.counts:
            return None
        held, touched = view.fold(lambda p: p.get("kind") == kind)
        # `§5 L4`'s per-kind counter is never decremented, so what the state has
        # lost of a kind is fixed even though the events themselves are gone.
        # That is the `KL` class, and it is why *"it was lost"* is not the same
        # sentence as *"it is unknowable"*.
        return (state.counts[kind] - held, touched)

    if of == "lost_at":
        pair = _bucket_pair(state, q.get("bucket"))
        if pair is None:
            return None
        return (pair[0], view.all_t)

    # `lost_weight` / `lost_weight_at` — the forcing region, and the one place
    # this engine abstains on a question the STREAM determines.
    w = q.get("w")
    if w not in view.alphabet:
        return None
    bucket = q.get("bucket") if of == "lost_weight_at" else None
    if of == "lost_weight_at" and _bucket_span(state, bucket) is None:
        return None
    admitted = bounds_lost_weight(state, view.alphabet, w, bucket)
    if admitted is None or len(admitted) != 1:
        return None
    return (admitted[0], view.all_t)


def census_support(q, touched, all_t):
    """`R9` clause 4's reading (B): the `t`s this fold read.

    A predicated subject cites exactly the reachable events its own predicate
    matched; every other subject folds the whole reachable set and cites it.
    Where a predicate matched nothing the whole reachable set is cited instead —
    the fold did read it, `§4.2.3` admits an empty `support` only for
    `kind == "absent"`, and the harness's sandwich (`touched ⊆ support ⊆
    reachable`) admits either.
    """
    if q.get("of") in PREDICATED_SUBJECTS and touched:
        return list(touched)
    return list(all_t)


# ---- the ledger, written by `ingest` -----------------------------------------

def description_of(state, t):
    """Does the engine hold that the event at `t` is a claim about a store?

    The whole of what the ledger asserts, and deliberately not more: `R9`
    clause 5 needs the engine to know that a re-ingested self-description is
    `generated` rather than observed, and that is a yes-or-no about a `t`.
    """
    if not isinstance(state, L8State):
        return False
    return t in state.described


def described_held(state):
    """How many recorded claims the store can still SHOW, through `read` alone.

    The Layer-8 form of a ledger this project keeps closing: `strain/l4`'s
    *"forgotten is exactly the set the engine abstains on"* and `strain/l5`'s
    kept-promise asymmetry. A marked `t` whose episode the budget took is still
    marked — the mark is not evictable and the episode is — so the engine can
    never re-promote a claim it has forgotten the content of, which is the one
    direction this asymmetry has to point.
    """
    if not isinstance(state, L8State):
        return 0
    return sum(1 for t in state.described if l7.read(state, t) is not None)


# ---- the write ---------------------------------------------------------------

def write(state, payload):
    """Ingest one event, marking it in the ledger if it is a claim about a store.

    Below Layer 8 this is the frozen Layer-7 write, unchanged — the capped engine
    IS the generation engine (`§7.4`). At Layer 8 the order is: read the claim's
    depth against the store as it stands, apply the frozen write, then record the
    claim at the `t` that write assigned, all inside one pure transition (`§2.1`).

    **The ledger is not evictable, and that is the layer rather than a
    convenience**: an entry an engine dropped is a self-description it could
    promote to observed fact, so an eviction path reaching it would be an engine
    that can be made to break `R9` clause 5's reach for `§5 L7`'s
    `promotion = 0` **by being poor**. What gives way is the episodic tier,
    exactly as at Layers 4, 5 and 7. Where the budget cannot house the entry even
    so, the engine refuses the **whole** transition under `§4.1.2` — `t` unspent,
    state unchanged — which is `README-l5 §0.1`'s rule for the prospection tiers
    applied to the tier this layer adds. On the binding artifact it never arises
    (`refused = 0`), because nothing in that stream is census-shaped.
    """
    check_canonical(payload)
    if not isinstance(state, L8State):
        return l7.write(state, payload)

    claims = describes_state(payload)
    if not claims:
        return l7.write(state, payload)

    # THE RESERVE, taken on the ONE path that can record a claim.
    #
    # `[L4]`'s Stage C found the opposite mistake and its lesson is applied here
    # before it cost a score (`BOUNDARY.log` line 23: *"the write path reserved
    # the forgetting record's remaining growth unconditionally and starved the
    # inherited two-event budget probe, so the reserve is now taken only on the
    # paths that can record a loss"*). A first draft of this file ran the frozen
    # Layer-7 write at the full cap and then discovered the ledger's two cells
    # had nowhere to go — refusing a transition eviction could comfortably have
    # afforded, since `§4.1.2`'s refusal is for the case where *no* eviction
    # frees room. Running the frozen write against a cap two cells lower makes
    # the Layer-4 eviction phases account for the entry before they stop, and it
    # can only make this engine STRICTER: the observable invariant is unchanged
    # and occupancy never approaches the real cap from above.
    reserve = state.budget_cap - DESCRIPTION_ENTRY_CELLS
    if reserve <= 0:
        return state, None                       # a deterministic refusal (§4.1.2)

    out, t = l7.write(replace(state, budget_cap=reserve), payload)
    if t is None:
        return state, None                       # a deterministic refusal (§4.1.2)

    ledger = tuple(sorted(set(out.described) | {t}))
    grown = replace(out, budget_cap=state.budget_cap, described=ledger,
                    occupancy=out.occupancy + DESCRIPTION_ENTRY_CELLS)
    if grown.occupancy > state.budget_cap:
        return state, None                       # a deterministic refusal (§4.1.2)
    return grown, t


# ---- the layers below, unchanged --------------------------------------------

read = l7.read
read_range = l7.read_range
recall = l7.recall
retained = l7.retained
current = l7.current
asof = l7.asof
profile = l7.profile
covers_from = l7.covers_from
chain_cells = l7.chain_cells
irreducible_cells = l7.irreducible_cells
rows_cells = l7.rows_cells
index_cells = l7.index_cells
pending_cells = l7.pending_cells
fired_cells = l7.fired_cells
fired_by = l7.fired_by
pending_iids = l7.pending_iids
fired_iids = l7.fired_iids
parts_of = l7.parts_of
profiles_of = l7.profiles_of
composed_only = l7.composed_only
material = l7.material
profile_of = l7.profile_of
is_compound = l7.is_compound
latest = l7.latest
compose = l7.compose
profile_form_ok = l7.profile_form_ok


# ---- the Answer (§7.2) & the generic query binding ---------------------------

def _answer(value, confidence, provenance):
    return {"status": "answer", "value": value,
            "confidence": confidence, "provenance": provenance}


def _abstain(confidence=NO_ANSWER, provenance=None):
    return {"status": "abstain", "value": None,
            "confidence": confidence, "provenance": provenance}


def _described_answer(value, support, t_asof, kind="aggregate"):
    """A self-descriptive Answer: reading (B)'s tag, and `generated` lineage.

    Two claims travel side by side and neither is the other, which is `R8`
    clause 4's rule applied by `R9` clause 5 rather than re-decided:

      * `provenance.kind` is `aggregate` — a member of `§4.2.3`'s **CLOSED**
        four-kind vocabulary, unchanged and unextended, saying how the answer
        reached the caller. No fifth kind is minted, which is what
        `README-l7 §5` called *an amendment wearing a fix's clothes* and `§9.2`
        forbids;
      * `lineage` is `generated` — a property of the ITEM. A self-description is
        composed content ABOUT the store: no stored event carries it (`recall` is
        false) and no stored content regenerates it (`derive` is not exactly
        true), so `R9` clause 5 rules it `generated` and `§5 L7`'s
        `promotion = 0` reaches it.

    The `confidence` is `CERTAIN` and it is **earned rather than defaulted**,
    which is the one place this layer touches `README-l6 §4`'s residual: the
    engine answers **only** where its own state determines the answer, and
    deciding that is the same computation as deciding whether to answer at all.
    `README-l8 §4` states exactly how far that reaches and what it does not close.
    """
    out = _answer(value, CERTAIN,
                  {"support": list(support), "kind": kind, "t_asof": t_asof})
    out["lineage"] = GENERATED
    return out


def query(state, q):
    """Answer a query (§7.2). Unsupported / un-capable queries abstain, never raise.

    `census` and `description` are the two ops this layer adds and the two
    Answers that carry a reading-(B) tag beside `generated` lineage. Everything
    else is Layer 7's Answer, byte for byte — including `generate`'s own
    `lineage` field — which is why `inheritance/l8`'s seven rows are green for a
    structural reason rather than a lucky one.
    """
    if not isinstance(state, L8State):
        return l7.query(state, q)
    if not isinstance(q, dict):
        return _abstain()
    op = q.get("op")

    if op == CENSUS_OP:
        got = census(state, q)
        if got is None:
            return _abstain()
        value, touched = got
        view_all = sorted(reachable(state))
        support = census_support(q, touched, view_all)
        if not support:
            # A state that can answer nothing has nothing to cite. `§4.2.3`
            # admits an empty `support` only for `kind == "absent"`, and a census
            # over an empty reachable set is not a justified negative — it is a
            # question this state cannot ground. `§7.3` says what to do.
            return _abstain()
        return _described_answer(value, support, max(0, state.next_t - 1))

    if op == DESCRIPTION_OP:
        # The ledger, read through `§7` rather than out of the state — the shape
        # `consolidation` (L4), `prospection` (L5), `calibration` (L6) and
        # `lineage` (L7) established for a layer's own diagnostic, and the FIRST
        # of them to answer TAGGED, because at Layer 8 a fact about state is the
        # layer's own subject and `R9` clause 4 settles its support.
        t_asof = max(0, state.next_t - 1)
        t = q.get("t")
        if t is not None:
            if not _plain_int(t) or t not in state.described:
                return _abstain()
            return _described_answer({"t": t}, [t], t_asof)
        value = {"described": len(state.described),
                 "cells": described_cells(state.described),
                 "held": described_held(state)}
        if not state.described:
            # A JUSTIFIED NEGATIVE, and the one place `§4.2.3`'s single bearer for
            # *"no bounded support"* actually fits: the engine holds no
            # self-descriptive claim, and `absent` is the closed vocabulary's own
            # word for that. Reading (A) is unavailable to a census — a count of
            # reachable events is not an abstention-as-answer — which is why `R9`
            # clause 4 took (B) there and why (A) is right here.
            return _described_answer(value, [], t_asof, kind="absent")
        return _described_answer(value, list(state.described), t_asof)

    return l7.query(state, q)          # Layers 1–7, unchanged (§7.3 below them)


# ---- snapshot / restore ------------------------------------------------------
#
# The body is Layer 7's plus one branch, and the envelope's `magic` differs
# because a snapshot must say which engine wrote it: a Layer-8 state restored
# through the Layer-7 reader would answer every retrieval correctly and have
# forgotten **which of its events are claims about itself**, which is exactly how
# `R9` clause 5's reach for `promotion = 0` breaks.

def _described_body(ledger):
    return list(ledger)


def _body(state):
    body = l7._body(state)
    body["described"] = _described_body(state.described)
    return body


def state_checksum(state):
    """SHA-256 hex over the canonical encoding of the full state body (§2.4)."""
    if not isinstance(state, L8State):
        return l7.state_checksum(state)
    return hashlib.sha256(encode(_body(state))).hexdigest()


def snapshot(state):
    """Canonical, checksummed serialization of the state (§7.1, §2.4)."""
    if not isinstance(state, L8State):
        return l7.snapshot(state)
    body = _body(state)
    checksum = hashlib.sha256(encode(body)).hexdigest()
    return encode({"magic": MAGIC, "checksum": checksum, "body": body})


def _described_from_body(raw):
    if not isinstance(raw, list):
        raise CorruptSnapshot("snapshot described branch is not an array")
    out = []
    for t in raw:
        if not _plain_int(t) or t < 0:
            raise CorruptSnapshot("snapshot described entry is not a logical time")
        if out and t <= out[-1]:
            raise CorruptSnapshot("snapshot described is not strictly ascending")
        out.append(t)
    return tuple(out)


def restore(data):
    """Rebuild a state from snapshot bytes; fail loudly on any corruption.

    A Layer-7 (or lower) snapshot restores through the frozen path below, so a
    capped engine's state round-trips exactly as it always did. The Layer-8 form
    is re-enveloped and handed to the **frozen Layer-7 reader**, so there is one
    implementation of that parse and not two — every guard it carries applies here
    unchanged and un-copied — and the ledger is then checked on its own terms: a
    `t` named twice, a rung below 1, or a total that does not reconcile with the
    recorded occupancy is a corrupt snapshot and not a quiet difference of opinion
    about what the engine was told about itself.
    """
    try:
        envelope = decode(data)
    except Exception as exc:                       # invalid JSON / UTF-8 / float
        raise CorruptSnapshot("snapshot is not decodable: %r" % (exc,))
    if not isinstance(envelope, dict) or frozenset(envelope.keys()) != _ENVELOPE_KEYS:
        raise CorruptSnapshot("snapshot envelope keys are wrong")
    if envelope["magic"] != MAGIC:
        return l7.restore(data)

    body = envelope["body"]
    if not isinstance(body, dict):
        raise CorruptSnapshot("snapshot body is not an object")
    if "described" not in body:
        raise CorruptSnapshot("snapshot body has no described branch")
    if hashlib.sha256(encode(body)).hexdigest() != envelope["checksum"]:
        raise CorruptSnapshot("snapshot checksum mismatch (corruption detected)")

    ledger = _described_from_body(body["described"])
    inner = dict(body)
    del inner["described"]
    inner["occupancy"] = body["occupancy"] - described_cells(ledger)
    base = l7.restore(encode({"magic": l7.MAGIC,
                              "checksum": hashlib.sha256(
                                  encode(inner)).hexdigest(),
                              "body": inner}))

    state = L8State(layer_cap=base.layer_cap, budget_cap=base.budget_cap,
                    occupancy=body["occupancy"], next_t=base.next_t,
                    last_cost=0, chains=base.chains, atlas=base.atlas,
                    irreducible=base.irreducible, counts=base.counts,
                    damaged=base.damaged, demotable=base.demotable,
                    kept=base.kept, verbatim=base.verbatim, index=base.index,
                    demotions=base.demotions, forgetting=base.forgetting,
                    pending=base.pending, fired=base.fired,
                    lineage=base.lineage, described=ledger)
    if accounted_occupancy(state) != body["occupancy"]:
        raise CorruptSnapshot("snapshot occupancy diverges from the accounted cost")
    return state


# ---- the generic engine interface (§7, INTERFACE.md) -------------------------

def empty():
    """A fresh, full Layer-8 engine state (adapter contract, §7)."""
    return new_state(layer_cap=LAYER, budget_cap=DEFAULT_BUDGET)


def make_engine(layer_cap, budget_cap=DEFAULT_BUDGET):
    """A fresh state capped at `layer_cap` (§7.4). 7 = the frozen generation engine."""
    return new_state(layer_cap=layer_cap, budget_cap=budget_cap)


def ingest(state, payload):
    """Append one event and fire what it satisfies; return `(state', caller t)`."""
    return write(state, payload)


def last_cost(state):
    """Integer work-unit cost of the most recent successful write (§3.3, §4.1)."""
    return state.last_cost
