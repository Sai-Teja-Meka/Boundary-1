"""corpora/l9birth/generator.py — the Layer-9 birth artifact.

Layer-9 Stage A, under `BOUNDARY-HIGH.md §3` (the substrate doctrine) as
`trials/ascension/l9/PRE-READ.md §2.3` carries it to this layer. `§5 L9` is
*"Birth — emit a functioning L1 successor from the self-model alone; successor
passes the entire frozen L1 suite"*, and the artifact a clause of that shape
needs is again a **triple**, with its third member SPLIT:

  1. a FROZEN EVENT STREAM — an ordinary `§8` corpus, seeded generator, output
     frozen, byte-match law binding unchanged. It is the EMITTER'S FUEL and
     nothing else changes about it (`PRE-READ §2.3` item 1);
  2. a FROZEN QUERY SET WITH ITS DECLARED CLASS TABLE — shipping in the SAME
     canonical JSON object as the stream, for `corpora/l6batteryb`'s reason
     carried forward. At Layer 9 the "query set" is TWO declared tables over two
     subjects: the **declared fuel population** (which prefixes of the stream an
     emission is taken on) and the **declared successor specification** (which
     fields an emission must declare, and how each is exhibited);
  3. a FROZEN DERIVATION PROCEDURE, in two halves and two files, because
     `PRE-READ §2.3` item 3 says the precedent argues two and only the first is
     an answer key: `trials/_l9derive.py` derives what the successor SHOULD be
     from the emitter's own snapshot, and `trials/_l9build.py` builds what a
     successor DOES from a specification. Only the first is hashed.

## THE ONE THING THIS ARTIFACT EXISTS TO MAKE FALSE

`PRE-READ §7.2` states the predicted stop in a sentence:

> *If a successor's specification does not vary with the emitter's stream, the
> hardcoded child clears the gate and emission groundedness measures nothing.*

So this stream is built in **six declared epochs**, each of which widens the
vocabulary the emitter can recover from its own state: new attribute keys, new
grammar weights, a new event kind. The six declared fuels are the six
cumulative prefixes, and **the specification derived at each is pairwise
distinct from the specification derived at every other** on a declared
VARYING CORE of fields. That is a theorem about these bytes and a replayed
engine, it is asserted by `trials/ops/l9/t_l9birth.py`, and it is what bounds
any emitter whose emission does not depend on its fuel — the HARDCODED CHILD —
by arithmetic rather than by a measurement of one fixture.

`R9` clause 6's holding applies with its authority left at Layer 8 and its
reasoning taken (`PRE-READ §6.3`): the specification is a function of the
`(artifact, engine, cap)` triple and not of the bytes alone, so the declared
substrate configuration freezes beside the stream exactly as `l8describe`'s
does — here as a RATIO per fuel, so the reading is scale-free.

## The `intend` payloads, and why they are here on purpose

`PRE-READ §4.3` records that the `lost_kind` divergence `[L8] [DOGFOOD]` found
has been measured on the dogfood triple and **on nothing else**, because
`l8describe` has the census class and no intentions and `l5stream` has the
intentions and no census class: *"A Layer-9 artifact carrying BOTH would be the
first to reach it. That is a substrate requirement Stage A may take or decline,
and either is defensible; what it may not do is take neither and describe the
seam as closed."*

This artifact TAKES it. From epoch 1 the stream carries `intend` payloads whose
conditions are readable and **never satisfiable** (`{"p":"kind","v":"harvest"}`
— a kind outside this grammar), so every intention stays PENDING, the pending
tier is not evictable (`README-l5 §0`), and the two lawful readings of one state
disagree in the open: `read(t)` returns each intention byte-exact while
`reachable` — which spans the Layer-4 row tiers, `verbatim` and the interval
table and never the prospection tiers — does not see them. The divergence then
propagates into the successor's specification, which is the part `PRE-READ
§4.2(a)` predicted and nobody had measured.

**Why the conditions never fire.** A firing is an event, and the frozen Layer-5
theorem *one caller ingest advances `t` by exactly one on an intention-free
stream* is safe on this artifact for the stronger reason that nothing here ever
fires: `f = 0` is measured per fuel by the ops trial rather than assumed from
the corpus's file shape. The registry note records the rest of that seam.

## Seeds and scale

`SEED = 12027`, outside `§8.5`'s holdout range and unused by any other artifact.
`EVENTS = 2400` in six epochs of 400. The scale is small on purpose and for a
sharper reason than `l8describe`'s: this stream is replayed through a whole
engine **once per declared fuel**, and every emission is then graded by running
a built successor over the frozen Layer-1 corpora. `[L4]`'s 663 s capped replay
is the standing warning about what a Stage-A corpus costs later.
"""

import json
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(_HERE))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from corpora import canon
from corpora.prng import Xorshift64


# ---- declared constants -----------------------------------------------------

SEED = 12027
EPOCHS = 6
EPOCH_EVENTS = 400
EVENTS = EPOCHS * EPOCH_EVENTS

ENTITIES = 40

#: The attribute keys each epoch ADDS. Cumulative: fuel `j` sees the union of
#: epochs `0..j`. This is the first of the three widenings that make the
#: derived specification a function of the fuel.
EPOCH_NEW_KEYS = (("hue", "grade"), ("loc",), ("rank",), ("tier",),
                  ("band",), ("zone",))

#: The grammar-weight alphabet each epoch draws from — the second widening. The
#: alphabet the emitter recovers from its own reachable set is a fact about the
#: state and not about this tuple, which is exactly the point.
EPOCH_WEIGHTS = ((1,), (1, 3), (1, 3), (1, 3, 7), (1, 3, 7), (1, 3, 7))

#: The third widening: a NEW EVENT KIND from epoch 1. `intend` is the Layer-5
#: form (`INTENTION_FORM = ("iid", "cond", "fire")`), it is readable, and it is
#: never satisfiable — see the module docstring.
INTENDS_PER_EPOCH = 3
INTEND_FIRST_EPOCH = 1
UNSATISFIABLE_KIND = "harvest"

VALUES = ("alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta")

#: The declared substrate configuration, as a RATIO of each fuel's own raw
#: episodic footprint (`R4` clause 2's reading, restated so the number is
#: scale-free, exactly as `l8describe`'s `CAP_DIVISOR` is). `//3` and not `//4`
#: for `l8describe`'s measured reason carried forward and re-measured here: at
#: `//4` the interval table does not fit, the engine sheds chains, entities are
#: damaged, and a state that lost everything has no specification worth
#: deriving. `trials/ascension/l9/ATTAINABILITY.md §2.3` records the numbers.
CAP_DIVISOR = 3

#: The DECLARED FUEL POPULATION — `PRE-READ §1.1`'s second open quantity, which
#: it says "is not visible in the cell" and which a Stage A owes. Six
#: cumulative prefixes, one per epoch.
FUEL_ENDS = tuple((j + 1) * EPOCH_EVENTS for j in range(EPOCHS))

#: The DECLARED SUCCESSOR SPECIFICATION — `PRE-READ §1.1`'s first open quantity
#: made concrete, and the denominator `BOUNDARY-HIGH.md §2.3`'s emission-
#: groundedness cell names ("the artifact's declared successor specification").
#:
#: Each field carries HOW IT IS EXHIBITED, because the artifact binds BOTH
#: sides: a field counts only if the derivation derives it from the emitter's
#: snapshot AND the built successor actually exhibits it. `behavioural` fields
#: are read off what the successor DOES with probe events; `structural` fields
#: are read off the birth record the successor carries in its own snapshot and
#: round-trips through `restore`. The weaker half is declared here rather than
#: discovered later — `R8` clause 5(a)'s shape, the weaker claim said out loud.
SPEC_FIELDS = (
    ("shapes", "behavioural",
     "kind -> the sorted field names of that kind's reachable payloads; the "
     "successor's row codec. Exhibited by what the successor stores as a row "
     "and what it stores verbatim."),
    ("keys", "behavioural",
     "the attribute keys the interval table still carries; the successor's key "
     "table. Exhibited by an `attr` on a declared key being stored as that "
     "key's integer index and on an undeclared key as the string."),
    ("header", "behavioural",
     "the cells the codec costs before one event is stored. Exhibited by "
     "`empty().occupancy`."),
    ("kinds", "structural",
     "sorted keys of `shapes` — the successor's declared kind vocabulary."),
    ("weights", "structural",
     "the grammar-weight alphabet of the reachable set."),
    ("entities", "structural",
     "distinct entities in the reachable set. DECLARED AND INVARIANT across "
     "every fuel here, and kept for that reason: the varying core is a "
     "declared subset and a field a fuel-independent emitter gets for free is "
     "part of the honest arithmetic."),
    ("reach", "structural",
     "the size of the reachable set: what the emitter can still answer for."),
    ("mean_cost_pm", "structural",
     "the mean raw cell cost of a reachable payload, in permille (`§3.5`), "
     "because the integer mean is 4 on every fuel and a statistic that does "
     "not vary cannot carry the theorem."),
)

#: The VARYING CORE: the declared fields the artifact asserts are pairwise
#: distinct across all four fuels. The theorem in the module docstring is stated
#: over exactly these, and `trials/ops/l9/t_l9birth.py` proves it on the replayed
#: engine rather than assuming it from the generator's intent.
VARYING_CORE = ("keys", "header", "reach", "mean_cost_pm")

FROZEN_PATH = os.path.join(_HERE, "l9birth.s12027.e2400.f6.json")


# ---- the stream -------------------------------------------------------------

def _keys_through(epoch):
    out = []
    for j in range(epoch + 1):
        out.extend(EPOCH_NEW_KEYS[j])
    return tuple(out)


def _stream(rng):
    """The frozen event stream: four epochs, each widening the vocabulary.

    Epoch 0 spawns every entity and then runs the `l4stream` mix — two
    assertions per note — over the epoch's own key and weight vocabulary. Each
    later epoch adds keys, may add weights, and from epoch 1 arms intentions.
    """
    events = []
    note_index = 0
    intend_index = 0

    for epoch in range(EPOCHS):
        end = (epoch + 1) * EPOCH_EVENTS
        keys = _keys_through(epoch)
        weights = EPOCH_WEIGHTS[epoch]

        if epoch == 0:
            for entity in range(1, ENTITIES + 1):
                events.append({"kind": "spawn", "entity": entity,
                               "class": "agent"})

        if epoch >= INTEND_FIRST_EPOCH:
            for _ in range(INTENDS_PER_EPOCH):
                events.append({
                    "kind": "intend",
                    "iid": intend_index,
                    "cond": {"p": "kind", "v": UNSATISFIABLE_KIND},
                    "fire": {"kind": "note",
                             "text_id": "f%05d" % (intend_index,),
                             "text": "firing %05d" % (intend_index,),
                             "importance": 1},
                })
                intend_index += 1

        while len(events) < end:
            for _ in range(2):
                if len(events) >= end:
                    break
                entity = 1 + rng.below(ENTITIES)
                key = keys[rng.below(len(keys))]
                value = VALUES[rng.below(len(VALUES))]
                events.append({"kind": "attr", "entity": entity, "key": key,
                               "val": value})
            if len(events) >= end:
                break
            weight = weights[rng.below(len(weights))]
            events.append({"kind": "note",
                           "text_id": "n%05d" % (note_index,),
                           "text": "note %05d body" % (note_index,),
                           "importance": weight})
            note_index += 1

    return events[:EVENTS]


def raw_cells(events):
    """`§4.1`'s raw episodic footprint under rule P: one cell per grammar atom.

    An event costs its payload's atoms plus one for the `t` the engine assigns
    (`§1.4`) — what `l4stream`, `l5stream` and `l8describe` each price and what
    `R4` clause 3 ruled general.
    """
    return sum(len(payload) + 1 for payload in events)


# ---- the declared fuel table -------------------------------------------------

def _fuels(events):
    """The declared fuel population: one entry per cumulative prefix.

    Each entry carries its own declared substrate configuration, because the cap
    is a ratio of the fuel's own footprint and a fuel with no cap has nothing to
    be honest about (`l8describe`'s reason, one layer on).
    """
    out = []
    for index, end in enumerate(FUEL_ENDS):
        prefix = events[:end]
        raw = raw_cells(prefix)
        out.append({
            "fid": index,
            "events": end,
            "epoch": index,
            "raw_cells": raw,
            "cap_divisor": CAP_DIVISOR,
            "budget_cap": raw // CAP_DIVISOR,
            "declared_keys": list(_keys_through(index)),
            "declared_weights": list(EPOCH_WEIGHTS[index]),
            "note": "cumulative prefix through epoch %d" % (index,),
        })
    return out


# ---- assembly ---------------------------------------------------------------

def generate_full(seed):
    rng = Xorshift64(seed)
    events = _stream(rng)
    fuels = _fuels(events)

    kind_counts = {}
    for payload in events:
        kind_counts[payload["kind"]] = kind_counts.get(payload["kind"], 0) + 1

    return {
        "battery": "l9birth",
        "seed": seed,
        "stream_events": len(events),
        "stream": events,
        "fuels": fuels,
        "spec_fields": [{"field": name, "exhibited": how, "note": note}
                        for name, how, note in SPEC_FIELDS],
        "varying_core": list(VARYING_CORE),
        "declared": {
            "epochs": EPOCHS,
            "epoch_events": EPOCH_EVENTS,
            "entities": ENTITIES,
            "epoch_new_keys": [list(k) for k in EPOCH_NEW_KEYS],
            "epoch_weights": [list(w) for w in EPOCH_WEIGHTS],
            "keys": list(_keys_through(EPOCHS - 1)),
            "kinds": sorted(kind_counts),
            "kind_counts": dict(sorted(kind_counts.items())),
            "values": list(VALUES),
            "intends": sum(1 for p in events if p["kind"] == "intend"),
            "unsatisfiable_kind": UNSATISFIABLE_KIND,
            "raw_cells": raw_cells(events),
            "cap_divisor": CAP_DIVISOR,
            "spec_field_count": len(SPEC_FIELDS),
            "fuel_count": len(FUEL_ENDS),
            # The emission-groundedness denominator, stated by the artifact so
            # no engine reports it about itself (`R8` clause 3).
            "spec_denominator": len(SPEC_FIELDS) * len(FUEL_ENDS),
            # The conformance denominator: the frozen Layer-1 battery's own four
            # trials, once per emission. `PRE-READ §2.1` is why this is applicable
            # as NUMBERS and not as trial functions.
            "conformance_clauses": ["chronicle", "sessions", "murk",
                                    "snapshot_restore_midstream"],
            "conformance_denominator": 4 * len(FUEL_ENDS),
        },
    }


def generate(seed):
    return generate_full(seed)


def frozen_bytes():
    """The exact byte content of the frozen artifact (trailing newline)."""
    return canon.canon_encode(generate_full(SEED)) + b"\n"


def load():
    """The frozen artifact, read from disk."""
    with open(FROZEN_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def main(argv):
    if "--write" in argv:
        data = frozen_bytes()
        with open(FROZEN_PATH, "wb") as fh:
            fh.write(data)
        artifact = generate_full(SEED)
        print("wrote %s (%d bytes)" % (FROZEN_PATH, len(data)))
        print("  stream: %d events, raw_cells %d"
              % (artifact["stream_events"], artifact["declared"]["raw_cells"]))
        for fuel in artifact["fuels"]:
            print("  fuel %d: %d events, raw %d, cap %d, keys %s, weights %s"
                  % (fuel["fid"], fuel["events"], fuel["raw_cells"],
                     fuel["budget_cap"], fuel["declared_keys"],
                     fuel["declared_weights"]))
        print("  kinds: %s" % (artifact["declared"]["kind_counts"],))
        return 0
    if "--check" in argv:
        with open(FROZEN_PATH, "rb") as fh:
            ok = fh.read() == frozen_bytes()
        print("byte-match OK" if ok else "BYTE-MATCH MISMATCH")
        return 0 if ok else 1
    print("usage: python3 -m corpora.l9birth.generator [--write|--check]")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
