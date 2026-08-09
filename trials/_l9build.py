"""trials/_l9build.py — THE CONFORMANCE HARNESS'S HALF of the third member.

`trials/ascension/l9/PRE-READ.md §2.3` item 3 splits Layer 9's derivation
procedure in two and says the precedent argues two files. `trials/_l9derive.py`
is the **answer key** — what a successor *should* be. This is the other half —
what a successor *is*: a frozen, engine-free, total constructor mapping

    (a codec, a birth record)  ->  a functioning Layer-1 engine

exposing exactly the `§7` surface `trials/adapters/INTERFACE.md` fixes and the
subset `PRE-READ §2.2` says `§5 L1` and `trials/_l1score.py` actually read:
`empty`, `ingest`, `query` (`read` and `read_range`), `snapshot`, `restore`,
plus `state.occupancy` and `state.budget_cap` as plain attributes.

**It is not hashed and is not an answer key.** What it produces is a machine.
Only `_l9derive.py`'s output carries the `sha256` `BOUNDARY-HIGH.md §3`'s hash
obligation pins.

## Why the codec and the birth record are TWO arguments

Because otherwise the layer cannot be measured. If a successor were `build(spec)`
for a frozen `build`, loyalty would be automatic and *"the successor's declared
specification"* would be a tautology — an emitter could not misdescribe what it
emits even if it wanted to, and the DISLOYAL SUCCESSOR baseline would not exist
to be killed. So an emission is a **pair**: the specification the emitter
declares (the birth record the successor carries in its own snapshot) and the
codec the successor actually runs. A loyal emitter passes the same thing twice.
An emitter that does not is measured, not assumed away.

## The successor's own configuration is not a free parameter

`PRE-READ §2.3` records this and it is honoured here rather than re-argued:

> *The frozen L1 battery pins its corpora (chronicle 50 000, sessions 5 000,
> murk 10 000) and its cap (`l1.empty()`, therefore `DEFAULT_BUDGET`) and its
> numbers. The natural worry — an emitter that chooses its child's budget cap
> grades its child easy — does not arise.*

So `DEFAULT_BUDGET` below is `core.engine`'s own default restated, and no
emitter may move it. What an emitter's specification DOES determine is the
successor's **cost model and state shape** — which is `PRE-READ §7.2`'s own
answer to the tension it names: *what it must make vary is not the successor's
behaviour — `§5 L1` fixes that — but its specification.*

## The codec, priced under rule P

| record | cells | why |
|---|---:|---|
| the shape table header | `1 + Σ_kind (1 + |fields_k|)` | a marker, then each declared kind's name and its non-`kind` field names, paid **once** |
| the key table header | `1 + |keys|` | a marker and one cell per interned attribute key |
| a **row** — a declared kind whose field set matches exactly | `1 + |fields_k|` | the `t`, then one cell per value; the names are in the header |
| a **verbatim record** — anything else | `1 + 2·|payload|` | the `t`, then a name AND a value per field; an undeclared shape pays for its own names |
| a non-`dict` payload | `2` | the `t` and the value; `murk`'s malformed family is canonical-valid and Retention judges no grammar |

`§5 L1`'s `F = 1000` is **untouched by the codec**, and that is the property
that makes a varying specification lawful at all: a row is rebuilt into its
payload by zipping the declared field names back onto the stored values, and
canonical JSON sorts object keys (`§2.4`), so a row-coded event and a verbatim
one read back as the *same bytes*. The codec moves what the state COSTS and
never what it ANSWERS.

## Positional `t`, and why the index costs nothing

`§1.3` makes `t` engine-assigned and dense, and a Layer-1 engine never evicts,
so the record for `t` is at position `t` of one list and `read(t)` is an index.
Layers 3 and 4 both had to price an index and say so (`README-l3 §0.2`,
`README-l4 §0`); this one is genuinely free and the reason is stated rather than
the saving quietly banked.
"""

import json


#: `core.engine`'s own default, restated. The successor's cap is pinned by the
#: conformance denominator and is not the emitter's to choose (`PRE-READ §2.3`).
DEFAULT_BUDGET = 1_000_000_000

MAGIC = "boundary1-l9-successor-snapshot"


def _encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


class SuccessorState(object):
    """The successor's state. `occupancy`, `budget_cap`, `next_t` as attributes.

    ## Purity, and the one place it is OBSERVATIONAL rather than structural

    `§2.1` makes every operation a pure function of state, and `ingest` below
    returns a NEW state object every time. What it does not always do is copy
    the record log: a state holds `(log, n)` and reads only `log[:n]`, and a
    write from the **tip** (`len(log) == n`) appends in place while a write from
    any older state copies. No state's own prefix can ever change, so nothing
    observable through `§7`'s three doors distinguishes this from a full copy —
    and the reason it is here rather than the obvious `list(records)` is
    measured and not stylistic: copying made the `chronicle` conformance run
    quadratic and cost **8.2 s per emission**, which at four declared fuels and
    six policies is a Stage A that prices itself out of its own suite.
    `trials/ops/l9/t_l9birth.py` asserts the branch case explicitly — ingest
    twice from one older state, and the two continuations must not see each
    other.
    """

    __slots__ = ("codec", "record", "log", "n", "occupancy", "budget_cap",
                 "next_t")

    def __init__(self, codec, record, log, n, occupancy, budget_cap, next_t):
        self.codec = codec
        self.record = record
        self.log = log
        self.n = n
        self.occupancy = occupancy
        self.budget_cap = budget_cap
        self.next_t = next_t

    @property
    def records(self):
        """The state's own record prefix — the only view any caller ever gets."""
        return self.log[:self.n] if self.n != len(self.log) else self.log


def normalise_codec(codec):
    """A codec is `{"shapes": {kind: [field, …]}, "keys": [key, …]}`, total.

    Anything malformed reads as *no declaration* rather than raising: this is a
    constructor that must accept whatever an emitter emits, including an
    emitter that emits nonsense, because a baseline that could crash the harness
    would be a baseline the harness had excused.
    """
    shapes = {}
    raw = codec.get("shapes") if isinstance(codec, dict) else None
    if isinstance(raw, dict):
        for kind, fields in raw.items():
            if not isinstance(kind, str) or not isinstance(fields, list):
                continue
            if not all(isinstance(f, str) and f != "kind" for f in fields):
                continue
            shapes[kind] = sorted(fields)
    keys = []
    raw_keys = codec.get("keys") if isinstance(codec, dict) else None
    if isinstance(raw_keys, list):
        keys = sorted({k for k in raw_keys if isinstance(k, str)})
    return {"shapes": shapes, "keys": keys}


def header_cells(codec):
    """The codec's fixed cost. The same arithmetic `_l9derive.header_cells` is."""
    total = 1
    for kind in sorted(codec["shapes"]):
        total += 1 + len(codec["shapes"][kind])
    total += 1 + len(codec["keys"])
    return total


class Successor(object):
    """A functioning Layer-1 engine, built from a codec and a birth record."""

    def __init__(self, codec, record):
        self.codec = normalise_codec(codec)
        self.record = record
        self._key_index = {k: i for i, k in enumerate(self.codec["keys"])}
        self._header = header_cells(self.codec)

    # -- §7.1's three doors, plus restore -------------------------------------

    def empty(self):
        return SuccessorState(self.codec, self.record, [], 0, self._header,
                              DEFAULT_BUDGET, 0)

    def cost(self, payload):
        """What one payload costs this codec, under rule P."""
        if not isinstance(payload, dict):
            return 2
        kind = payload.get("kind")
        fields = self.codec["shapes"].get(kind) if isinstance(kind, str) else None
        if fields is not None and \
                sorted(k for k in payload if k != "kind") == fields:
            return 1 + len(fields)
        return 1 + 2 * len(payload)

    def _store(self, payload):
        """The stored record for a payload: a row, or a verbatim entry."""
        if isinstance(payload, dict):
            kind = payload.get("kind")
            fields = self.codec["shapes"].get(kind) \
                if isinstance(kind, str) else None
            if fields is not None and \
                    sorted(k for k in payload if k != "kind") == fields:
                values = []
                for field in fields:
                    v = payload[field]
                    if field == "key" and isinstance(v, str) and \
                            v in self._key_index:
                        values.append(self._key_index[v])
                    else:
                        values.append(v)
                return ["r", kind, values]
        return ["v", payload]

    def _load(self, entry):
        """Invert `_store`. Byte-exactness lives here and nowhere else."""
        if entry[0] == "v":
            return entry[1]
        kind, values = entry[1], entry[2]
        fields = self.codec["shapes"][kind]
        payload = {"kind": kind}
        for field, v in zip(fields, values):
            if field == "key" and isinstance(v, int) and \
                    not isinstance(v, bool) and 0 <= v < len(self.codec["keys"]):
                payload[field] = self.codec["keys"][v]
            else:
                payload[field] = v
        return payload

    def ingest(self, state, payload):
        """`§7.1`: append one event, return `(state', t)`; `t is None` on refusal.

        `§4.1.2`: a refusal is total — `t` unspent, state unchanged — and a
        Layer-1 engine does not evict, so a full cap refuses rather than making
        room.
        """
        price = self.cost(payload)
        if state.occupancy + price > state.budget_cap:
            return state, None
        t = state.next_t
        entry = self._store(payload)
        if state.n == len(state.log):
            log = state.log
            log.append(entry)
        else:
            log = state.log[:state.n] + [entry]
        return SuccessorState(state.codec, state.record, log, state.n + 1,
                              state.occupancy + price, state.budget_cap,
                              t + 1), t

    def read(self, state, t):
        if not isinstance(t, int) or isinstance(t, bool):
            return None
        if not 0 <= t < state.n:
            return None
        return {"payload": self._load(state.log[t]), "t": t}

    def query(self, state, q):
        """`§7.2`'s Answer, `§7.3`'s cardinal rule: abstain, never raise."""
        if not isinstance(q, dict):
            return self._abstain()
        op = q.get("op")
        if op == "read":
            got = self.read(state, q.get("t"))
            if got is None:
                return self._abstain()
            return {"status": "answer", "value": got, "confidence": 1000,
                    "provenance": {"support": [got["t"]], "kind": "recall",
                                   "t_asof": max(0, state.next_t - 1)}}
        if op == "read_range":
            lo, hi = q.get("lo"), q.get("hi")
            if not isinstance(lo, int) or not isinstance(hi, int) or \
                    isinstance(lo, bool) or isinstance(hi, bool):
                return self._abstain()
            lo = max(0, lo)
            hi = min(state.n - 1, hi)
            out = [self.read(state, t) for t in range(lo, hi + 1)]
            out = [o for o in out if o is not None]
            return {"status": "answer", "value": out, "confidence": 1000,
                    "provenance": {"support": [o["t"] for o in out],
                                   "kind": "recall",
                                   "t_asof": max(0, state.next_t - 1)}}
        return self._abstain()

    @staticmethod
    def _abstain():
        return {"status": "abstain", "value": None, "confidence": 0,
                "provenance": None}

    def snapshot(self, state):
        """Pure, canonical, round-tripping (`§2.4`, `§7.1`).

        The **birth record** rides in the body, which is what makes a structural
        specification field exhibited rather than merely claimed: it survives
        `restore`, it is in the bytes a harness reads, and an emitter that
        declared one thing and built another leaves both halves visible here.
        """
        body = {
            "layer": 1,
            "codec": {"shapes": {k: list(v) for k, v in
                                 sorted(self.codec["shapes"].items())},
                      "keys": list(self.codec["keys"])},
            "birth_record": self.record,
            "occupancy": state.occupancy,
            "budget_cap": state.budget_cap,
            "next_t": state.next_t,
            "records": state.records,
        }
        return _encode({"magic": MAGIC, "body": body})

    def restore(self, data):
        envelope = json.loads(bytes(data).decode("utf-8"))
        body = envelope["body"]
        log = body["records"]
        return SuccessorState(self.codec, body.get("birth_record"),
                              log, len(log), body["occupancy"],
                              body["budget_cap"], body["next_t"])


def build(codec, record):
    """The constructor. Total: any emitted pair yields a functioning engine."""
    return Successor(codec, record)
