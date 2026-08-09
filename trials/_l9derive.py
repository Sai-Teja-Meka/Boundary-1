"""trials/_l9derive.py — THE FROZEN DERIVATION PROCEDURE, Layer 9's half of it.

The third member of a Layer-9 artifact's triple, and the half that is an
**answer key**. `trials/ascension/l9/PRE-READ.md §2.3` item 3 says the third
member SPLITS at this layer and that the precedent argues two files:

> *At Layer 8 the procedure read `(stream, trace, snapshot)` and returned an
> expected answer. At Layer 9 two different things are needed: a **derivation**
> — what the successor should be, derived from the emitter's own snapshot,
> engine-free and forbidden to import the emitter — and a **conformance
> harness** — what the successor does, which is not a derivation at all but
> `_l1score` plus §2.2's contract subset. … the precedent
> (`trials/_l8derive.py`, committed source in a file of its own) argues two,
> because only the first is an answer key and only the first can be hashed as
> one.*

This file is the first. `trials/_l9build.py` is the second, and it is **not**
hashed, because what it produces is a machine and not a key.

    (the frozen stream, an emitter's ingestion trace, an emitter's canonical
     snapshot bytes)   ->   the specification the successor SHOULD declare

## The four `BOUNDARY-HIGH.md §3` constraints, and how each is met here

* **It reads `snapshot`, never an `Answer`.** Every function below takes the
  emitter's canonical snapshot bytes and the frozen stream. Nothing the emitter
  *says* reaches this module — a key derived from the emitter's own testimony
  would be `R8` clause 3's self-reported denominator with the roles swapped.
  The one emitter-produced input besides the snapshot is the ingestion trace,
  which is `§7.1`'s own return value and not an `Answer`.
* **One reading, two implementations, asserted to agree.**
  `trials/ops/l9/t_l9birth.py` asserts this module's reachable set against the
  emitter's own `read(t)` verb event by event, in the shape `ops/l4`–`ops/l8`
  each established — **and it is where the `lost_kind` divergence stops being a
  field note**, because on this artifact the two readings do NOT agree on the
  `intend` payloads and the trial states the disagreement as the finding rather
  than as a failure. See `REACH_READING` below.
* **It may not import the engine.** There is no `core.` or `adapters.` import
  in this file, and the ops trial asserts that by scanning its source, in `R8`
  clause 1's class-E form.
* **Its class must contain questions no field carries.** That is the artifact's
  burden and the specification's shape is what discharges it: not one declared
  field is a single field of the emitter's snapshot. Every one is a fold over
  the reachable set, and `reachable` is itself a fold over three tiers.

## THE DECLARED READING, and the divergence it declares

`REACH_READING` names the tiers the reachable fold spans, and it is copied from
`_l8derive.reachable_payloads`'s own reading rather than imported, because the
two modules must be able to disagree without one silently following the other.
`PRE-READ §4.2(c)` proposed a candidate clause for exactly this situation —

> *where two lawful readings of one state disagree about the same question, an
> engine may not silently pick one — either the artifact declares the reading,
> or the answer abstains*

— and this artifact **declares the reading**. It is stated here, in the
procedure, so that a successor whose specification omits the `intend` kind is
omitting it *for a declared reason* and not by an accident of which fold ran.
`ATTAINABILITY.md §6` measures what the declaration costs.
"""

import json


#: The tiers the reachable fold spans, declared. `verbatim` / `events` are the
#: pre-Layer-4 episodic tiers, `kept` / `demotable` / `irreducible` the Layer-4
#: row tiers, `chains` the interval table. **`pending` and `fired` are NOT
#: spanned** — the Layer-5 prospection tiers regenerate an intention from the
#: ledger rather than holding a row for it, so a fold over the tiers above does
#: not see them while `read(t)` does. That is the `lost_kind` divergence
#: (`shell/dogfood/FIELD.md`, 2026-08-09; `BOUNDARY.log` line 55), and it is
#: DECLARED here rather than discovered.
REACH_READING = ("kept", "demotable", "irreducible", "chains",
                 "verbatim", "events")

UNREAD_TIERS = ("pending", "fired")


def body_of(snapshot_bytes):
    """The canonical body of a `§7.1` snapshot, as a plain document."""
    envelope = json.loads(snapshot_bytes.decode("utf-8"))
    if not isinstance(envelope, dict) or "body" not in envelope:
        raise ValueError("snapshot envelope carries no body (§7.1)")
    body = envelope["body"]
    if not isinstance(body, dict):
        raise ValueError("snapshot body is not a mapping (§2.4)")
    return body


def _row_groups(body):
    for name in ("kept", "demotable", "irreducible"):
        for group in body.get(name, ()) or ():
            if isinstance(group, list) and len(group) == 3:
                yield group


def reachable_payloads(body, stream):
    """`{t: payload}` for every logical time the DECLARED READING can answer.

    Identical in substance to `_l8derive.reachable_payloads` and written out
    rather than imported: `REACH_READING` is this artifact's declared reading
    and a later artifact may declare another one. The payload is taken from the
    FROZEN STREAM at that `t`; what the snapshot decides is *which* `t`s.
    """
    reach = {}
    for group in _row_groups(body):
        rows = group[2]
        if not isinstance(rows, list):
            continue
        for row in rows:
            if isinstance(row, list) and row and isinstance(row[0], int):
                reach[row[0]] = None
    for entry in body.get("chains", ()) or ():
        if not (isinstance(entry, list) and len(entry) == 2):
            continue
        for per_entity in entry[1] or ():
            if not (isinstance(per_entity, list) and len(per_entity) == 2):
                continue
            for stamped in per_entity[1] or ():
                if isinstance(stamped, list) and stamped and \
                        isinstance(stamped[0], int):
                    reach[stamped[0]] = None
    for name in ("verbatim", "events"):
        for record in body.get(name, ()) or ():
            if isinstance(record, dict) and isinstance(record.get("t"), int):
                reach[record["t"]] = None
            elif isinstance(record, list) and record and \
                    isinstance(record[0], int):
                reach[record[0]] = None
    return {t: stream[t] for t in sorted(reach) if 0 <= t < len(stream)}


def grammar_weight(payload):
    """`l3_forgetting.grammar_weight`, restated — the reading, not the import."""
    if isinstance(payload, dict):
        w = payload.get("importance")
        if isinstance(w, int) and not isinstance(w, bool) and w >= 1:
            return w
    return 1


def permille(numerator, denominator):
    """`§3.5`: an exact ratio in permille, halves to the EVEN neighbour.

    Integers only — the numerator is multiplied out before the division, so no
    `Fraction` and certainly no float appears on this path (`§2.2`).
    """
    if denominator == 0:
        return None
    scaled = numerator * 1000
    floor, rest = divmod(scaled, denominator)
    twice = 2 * rest
    if twice > denominator:
        return floor + 1
    if twice < denominator:
        return floor
    return floor if floor % 2 == 0 else floor + 1


# --- the header arithmetic ----------------------------------------------------
#
# The codec's fixed cost, priced under rule P (`R4` clause 3: one cell, one
# grammar atom) and stated HERE rather than inside the builder, because
# `header` is a DECLARED SPECIFICATION FIELD and a builder that computed its own
# header would be grading itself.

def header_cells(shapes, keys):
    """`1` for the shape table + `len(fields)` per declared kind + `1 + len(keys)`.

    A declared kind's header entry costs its kind name plus one cell per
    non-`kind` field name, which is `len(fields)`; the key table costs a marker
    plus one cell per interned key.
    """
    total = 1
    for kind in sorted(shapes):
        total += 1 + len(shapes[kind])
    total += 1 + len(keys)
    return total


# --- the derivation -----------------------------------------------------------

def derive_spec(body, stream):
    """The specification the emitter's OWN STATE determines. The answer key.

    Every field is a fold over the reachable set under the declared reading —
    not one is a single field of the snapshot, which is `BOUNDARY-HIGH.md §3`'s
    fourth constraint discharged by the shape of the specification rather than
    by a bench.
    """
    reach = reachable_payloads(body, stream)
    shapes = {}
    for payload in reach.values():
        if not isinstance(payload, dict):
            continue
        kind = payload.get("kind")
        if not isinstance(kind, str):
            continue
        fields = sorted(k for k in payload if k != "kind")
        shapes.setdefault(kind, fields)
    keys = sorted({p.get("key") for p in reach.values()
                   if isinstance(p, dict) and isinstance(p.get("key"), str)})
    weights = sorted({grammar_weight(p) for p in reach.values()})
    entities = len({p.get("entity") for p in reach.values()
                    if isinstance(p, dict) and isinstance(p.get("entity"), int)
                    and not isinstance(p.get("entity"), bool)})
    cost = sum(len(p) + 1 for p in reach.values() if isinstance(p, dict))
    return {
        "shapes": {k: list(v) for k, v in sorted(shapes.items())},
        "keys": list(keys),
        "header": header_cells(shapes, keys),
        "kinds": sorted(shapes),
        "weights": list(weights),
        "entities": entities,
        "reach": len(reach),
        "mean_cost_pm": permille(cost, len(reach)) if reach else None,
    }


def derive_all(artifact, bodies):
    """`{fid: specification}` over the declared fuel population.

    `bodies` is `{fid: snapshot bytes}` — one emitter state per declared fuel.
    Recomputed, never recorded.
    """
    stream = artifact["stream"]
    return {fuel["fid"]: derive_spec(bodies[fuel["fid"]], stream)
            for fuel in artifact["fuels"]}


def key_bytes(specs):
    """The derived key's canonical bytes, for `§3`'s hash obligation.

    A list of `[fid, [[field, value], …]]` in `fid` order, each field list in
    field order — canonical by construction (`§2.4`), integers, strings and
    lists only, no float anywhere.
    """
    rows = []
    for fid in sorted(specs):
        spec = specs[fid]
        rows.append([fid, [[name, spec[name]] for name in sorted(spec)]])
    return json.dumps(rows, ensure_ascii=False, separators=(",", ":"),
                      sort_keys=True).encode("utf-8")
