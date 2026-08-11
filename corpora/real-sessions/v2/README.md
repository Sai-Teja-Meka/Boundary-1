# `corpora/real-sessions/v2` — the transfer corpus, re-cut at the ladder's top

`[L9] [PACKAGE]`, 2026-08-11. The second **real-data** corpus in this project,
and the one that was **owed for four days and blocked for all of them**.

```
real-sessions.v2.n66.jsonl   66 events, 935 397 bytes, canonical JSONL (§2.4)
MANIFEST.json                the checksum manifest §8.8 requires
```

`sha256 = 5e817e2b` — shortened to eight, per the convention below; the binding
number is in `MANIFEST.json` at full length, where the law reads it.

## What it is, and what is new in it

A frozen snapshot of this project's own accumulated **dogfood store**
(`shell/dogfood/store/store.json`) — the session summaries and promises the
project has written about itself, from `[L0] [FORGE]` to `[L9] [RULING]`. `v1`
was cut at `[L4] [STRAIN]`, twenty-five events and one declared kind. This one
carries **two**:

| | `v1` (2026-07-26) | `v2` (2026-08-11) |
|---|---|---|
| events | 25 | **66** |
| `session_summary` | 25 | **62** |
| `intend` | — | **4** |
| canonical JSONL bytes | 158 828 | **935 397** |
| raw episodic footprint (`event_cost`, rule P) | 12 257 cells | **58 304** |
| claimed layers at the cut | 4 of 9 | **9 of 9** |

**It is fuel by construction, not by conversion**, and that was checked per kind
before a byte was written — the property the whole transfer tier rests on:

* `session_summary` — `event.build_payload(event.summary_of_payload(p)) == p`,
  **62 of 62**;
* `intend` — `l5.rebuild_intention(p["iid"], p["cond"], p["fire"]) == p` and
  `l5.arms(p) is not None`, **4 of 4**.

So freezing is a copy. `trials/ops/packaging/t_real_sessions.py` re-asserts the
`session_summary` half on the frozen bytes on every suite run, and
`t_real_sessions_v2.py` asserts the `intend` half beside it, because a corpus
that claimed to be fuel and was not would be the quietest possible way to fake a
transfer result.

## Why it exists now and not on 2026-08-07

`[L7] [PACKAGE]` repeated `v1`'s freeze procedure at current scale and **stopped**
— `corpora/real-sessions/V2-FREEZE-STOPPED.md` is that record, and it stands
unedited. The scrub found one thing: `v1`'s own corpus checksum, written in full
inside the `[L4] [PACKAGE]` session summary at store `t = 25`. *"A finding stops
a freeze and a human decides."*

`BOUNDARY-RULINGS.md R11` (2026-08-10) is the human deciding, and it is what
this directory is downstream of:

* **clause 1** disposed of the finding **by policy and not by exception** — a
  checksum written into session-summary prose is written at **eight** hex
  characters, uniformly and forward-binding on every `remember`, with the one
  historical lapse brought under the same decision that already governed its two
  siblings. `SCRUB_PATTERNS` was **not** narrowed: `long_hex` keeps its
  32-character threshold and its stated reason. The store was brought to where
  the instrument already pointed;
* **clause 2** pinned `trials/_l7tasks.py::_substrate_rows` to `payloads("v1")`,
  so `R8` clause 1's **85 954** goes on describing the same 25 events it always
  described — **by law and not by luck**, because today `LATEST` and `"v1"` still
  return the same list and a check on the value alone would notice nothing;
* **clause 4** ratified the stop itself as **correct conduct** and named it the
  precedent for every freeze this project runs;
* **clause 6** **unblocked** the freeze and expressly did **not execute** it,
  naming the cut *"the final `PACKAGE`'s sixth deliverable"* and binding this
  session to three things: run the scrub as a gate, do not invert the order, and
  move neither `REFUSED_STOCK` nor 85 954.

**All three bindings were obeyed and the third is checkable**: `REFUSED_STOCK`
is unchanged, `_l7tasks.substrate_survey()` returns **85 954** with `v2` frozen
exactly as it did without it, and `trials/ops/packaging/t_real_sessions_v2.py`
now measures that against a `v2` that exists rather than against one that does
not — which is the first time clause 2's pin has had anything to hold back.

## The scrub — run as a GATE, not as a formality

**0 findings, 0 removals, 66 of 66 events frozen unmodified**, over 935 397
bytes, seven families (`email`, `url`, `absolute_path`, `windows_path`,
`credential`, `long_hex`, `ipv4`) declared as data in
`corpora/real_sessions.py::SCRUB_PATTERNS`.

Three things about that result, stated rather than left as a clean manifest line:

* **It is a pass the ruling could not guarantee.** `R11` clause 6(1) is explicit
  that clause 1 is *"a policy and not a dispensation"* — if the scrub had found
  something on the store **as this session found it**, the freeze would have
  stopped again, under clause 4. It found nothing because clause 1's remedy is
  the kind that holds forward, not because a session was allowed past.
* **It is the same instrument, unchanged.** Refusing to narrow `long_hex` in
  2026-08-07 is what makes this pass mean anything four days later. A scrub
  widened to admit its one finding would have cleared the same corpus and said
  nothing about it.
* **The scrub reports; it never edits.** That sentence of `v1`'s README is
  unamended and was obeyed twice — once by the session that stopped, once here.

## The convention this document follows

`R11` clause 1's policy governs **session-summary prose**, which is what a corpus
carries and therefore what the scrub reads. This README is not in the corpus and
the policy does not reach it. It follows the same form anyway — **checksums at
eight hex characters in prose, at full length in the manifest** — because the
manifest is *data the law reads* and a README is *prose a human reads*, and the
one lapse `R11` had to rule on was a checksum in prose. Uniformity here costs
nothing and removes the shape of the mistake. `v1`'s README carries its own
checksum at full length and is **frozen and unedited**; that is where the
superseded form stands, per `R6` clause 3.

## Why `v2`, and what `v1` keeps

§9.2 forbids editing a frozen artifact, so this is a **new version directory**
with its own manifest and its own checksum. `v1` keeps its bytes and its
checksum forever, is still registered, still checksum-checked on every suite run,
and is still the corpus every published `v1` transfer number was measured on.
**Refinements re-freeze; they never re-write.**

Cut at:

| | |
|---|---|
| store file sha256 | `046742ac` |
| store state checksum | `a77c863c` |
| store `next_t` | 66 |
| repository commit | `32949b06` |

The cut point is the store **before this session's own ritual `remember`** — the
same cut point `v1` used and for the same reason: *"the corpus is what the store
was when it was frozen, and the log line that records the freeze is written after
it."*

## What it is good for, and what it is not

It is the **transfer tier** of the scorecard, and it is the first version of it
cut from a store that has seen the whole ladder. `packaging/README-public.md`
carries the numbers and the reading. The short version, and it is not
flattering to the upper layers: **five more claimed layers and 41 more events
did not make this store gradable above Layer 4.** Layers 5, 6 and 7 are still
`n/a`, for the same three different reasons, and each reason got *sharper* rather
than weaker — which is the finding, and it is published rather than buried.

It is **not** a gate corpus, and no ratified threshold binds on it. It is 66
events written by one project about itself: too small to gate anything, and about
a subject the engine's designers were not neutral about. It is evidence about
*transfer*, which is exactly the thing synthetic corpora cannot supply — and it
is the **only** independent check this record has on *"the corpora are ours"*,
which is why `packaging/HONESTY.md` and `README-public.md` both name its size as
the record's single biggest exposure rather than waiting to be asked.
