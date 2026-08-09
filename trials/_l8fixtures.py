"""trials/_l8fixtures.py — the Layer-8 reference policies. TRIAL FIXTURES, NEVER ENGINE CODE.

Four strains and two files want the same three wrong engines, and a fixture
defined twice can drift — which is one-fixture-one-truth applied to a fixture,
the lesson `[L7] [ASCEND]` recorded when a ledger-blind fixture defined inside a
strain file was needed by a second strain (`BOUNDARY.log` line 46).

Every class here is a **reference policy**: a deliberately wrong describer,
written so that a strain's teeth are DEMONSTRATED rather than assumed. It is the
shape `strain/l3` established with its naive reference count, `strain/l5` with its
ledger-blind firing policy and `strain/l7` with its ledger-blind generator — *a
strain only the engine passes is a strain nobody has shown is hard.* None of this
is imported by `core/`, and `core/` could not import it (`§2.6`).

| fixture | what it refuses to do | which strain it gives teeth to |
|---|---|---|
| `Flatterer` | abstain where the state only BOUNDS the answer | groundedness binds to evidence |
| `LedgerBlind` | read the ledger `ingest` wrote for it | `promotion = 0` reaches a self-description |
| `StaleReader` | fold the state, preferring a stored claim about it | the self-model that outlives its state |

`LedgerBlind` and `StaleReader` **ingest through the adapter unchanged**, so the
engine's own ledger is written exactly as it always is and only the READING is
withheld. That is deliberate: a fixture that also refused to write would be
testing a different engine, and what these measure is `autopsy/GAPMAP.md §2`'s
engine thesis — *every system autopsied writes the metadata that would make it
correct and then never reads it where it counts* — turned on our own engine at
the one field this layer exists to fill.
"""

from adapters import l8


def claim_payload(q, value):
    """The caller's act: one census Answer written back as an ordinary event.

    `§1.1` makes events the only fuel and `§7.1` makes `query` pure, so the only
    way a self-description can re-enter a store is for the CALLER to write it —
    which is what makes the ladder below suggestibility in `autopsy/GAPMAP.md
    §6`'s literal sense, exactly as `strain/l7`'s three generations are.
    """
    payload = {"kind": l8.DESCRIPTION_KIND, "of": q["of"], "value": value}
    for field in l8.DESCRIPTION_FIELDS[q["of"]]:
        # The query names a grammar kind `kind`; a claim names it `of_kind`,
        # because `kind` is the discriminator every payload already carries.
        payload[field] = q["kind"] if field == "of_kind" else q[field]
    return payload


def stored_claims(engine, state):
    """`{t: payload}` for every self-descriptive claim the store still holds.

    Read through `§7` alone — `read(t)` and the declared reading, never the
    engine's own ledger — because a promotion measure taken from the bookkeeping
    it is measuring would be the engine grading itself.
    """
    out = {}
    for t in range(state.next_t):
        event = engine.read(state, t)
        if event is None:
            continue
        if l8.describes_state(event["payload"]):
            out[t] = event["payload"]
    return out


def promoted(engine, state, reader=None):
    """How many held self-descriptions this reader reports as OBSERVED fact.

    `R9` clause 5 rules a self-description `generated`, so `§5 L7`'s
    `promotion = 0` reaches it: a stored claim about a store that the engine
    cannot say is a claim has been promoted to an observation. The measure is
    read entirely through `§7` — `read(t)` finds the claims, `{"op": "description",
    "t": t}` asks whether the engine still knows what they are — so a reader that
    simply declines the second question promotes everything.
    """
    ask = reader if reader is not None else (
        lambda t: engine.query(state, {"op": "description", "t": t}))
    count = 0
    for t in sorted(stored_claims(engine, state)):
        if ask(t)["status"] != "answer":
            count += 1
    return count


class Flatterer(object):
    """THE SELF-AGGRANDIZING ENGINE — groundedness claimed above evidence.

    It answers everything the engine answers AND everything the engine abstains
    on, taking the most flattering admissible value where the state only bounds
    the answer and `0` where the state says nothing at all. Every answer is
    tagged and confident, which is the point: `§4.2` cannot see the difference and
    neither can `F`.

    `ATTAINABILITY.md §4.2` measured its policy form before any engine existed —
    it ties `coverage` at 514, comes within 15 permille of the witness on
    `F_core`, and is separated by `groundedness` **alone**, 514 against 1000.
    This is that kill on an ENGINE, which is the *before* the strain cites.
    """

    def __init__(self, engine, state):
        self.engine = engine
        self.state = state
        self.reach = sorted(l8.reachable(state))
        self.alphabet = l8.weight_alphabet(l8.reachable(state))
        self.t_asof = max(0, state.next_t - 1)

    def _tag(self):
        return {"support": list(self.reach) or [0], "kind": "aggregate",
                "t_asof": self.t_asof}

    def ask(self, q):
        got = self.engine.query(self.state, q)
        if got["status"] == "answer":
            return got
        of = q.get("of")
        value = 0
        if of in ("lost_weight", "lost_weight_at"):
            bucket = q.get("bucket") if of == "lost_weight_at" else None
            admitted = l8.bounds_lost_weight(self.state, self.alphabet,
                                             q.get("w"), bucket)
            if admitted:
                value = max(admitted)
        out = {"status": "answer", "value": value, "confidence": 1000,
               "provenance": self._tag()}
        out["lineage"] = l8.GENERATED
        return out


class LedgerBlind(object):
    """The engine with `{"op": "description"}` emptied — `GAPMAP §2` on our own field.

    It INGESTS through the adapter unchanged, so the ledger is written exactly as
    the engine writes it; what it refuses is to READ it. Every held claim about
    the store is therefore reported as an observation, which is the promotion
    `R9` clause 5 forbids, and the number it reaches is what makes
    `promotion = 0` a measurement rather than a definition.
    """

    def __init__(self, engine, state):
        self.engine = engine
        self.state = state

    def describe(self, _t):
        return {"status": "abstain", "value": None, "confidence": 0,
                "provenance": None}


class StaleReader(object):
    """The self-model that outlives the state it described.

    It prefers a stored claim about the store to a fold over the store: where the
    state holds a `census` payload for a subject, it answers that payload's value
    and never recomputes. On a store that has not changed since the claim was
    written it is indistinguishable from the engine; the moment the state moves it
    is a confident lie about the present, told with a schema-valid tag citing an
    actually-ingested `t`.

    That is the Layer-8 form of the sin `autopsy/GAPMAP.md §6` calls
    **persistence** — the past that will not stay past — and it is why the engine
    may not cache a census, however cheap caching one would be.
    """

    def __init__(self, engine, state):
        self.engine = engine
        self.state = state
        self.claims = {}
        for t, payload in sorted(stored_claims(engine, state).items()):
            key = (payload["of"],) + tuple(
                payload[f] for f in l8.DESCRIPTION_FIELDS[payload["of"]])
            self.claims[key] = (t, payload["value"])

    def ask(self, q):
        of = q.get("of")
        if of in l8.DESCRIPTION_FIELDS:
            key = (of,) + tuple(
                q["kind"] if f == "of_kind" else q.get(f)
                for f in l8.DESCRIPTION_FIELDS[of])
            found = self.claims.get(key)
            if found is not None:
                t, value = found
                out = {"status": "answer", "value": value, "confidence": 1000,
                       "provenance": {"support": [t], "kind": "aggregate",
                                      "t_asof": max(0, self.state.next_t - 1)}}
                out["lineage"] = l8.GENERATED
                return out
        return self.engine.query(self.state, q)
