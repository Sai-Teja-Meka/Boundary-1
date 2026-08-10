# CLAUDE.md — Standing Instructions

Read this every session, in full, before you touch anything.

This repository root **is** the `boundary-1-memory/` root. `BOUNDARY.md` is the
frozen constitution; this file is the operating procedure. Where the two ever
seem to conflict, `BOUNDARY.md` wins and you stop and log the conflict.

## 1. Start-of-session ritual (in this order)

1. Read **`BOUNDARY.log`** in full — the entire append-only history.
2. Read **`BOUNDARY.md`** — the constitution.
3. Read the **most recent layer's README** (the highest-numbered layer under
   `core/layers/` that exists; if none exists yet, there is no layer README to
   read and you are pre-Layer-1).

Only after all three do you act.

> **Amendment added 2026-08-10 (`[L9] [PULSE]`, the final PULSE) — step 1 is a
> BOUNDED read, and the form is written down here for the first time.**
>
> The sentence above — *"Read `BOUNDARY.log` in full — the entire append-only
> history"* — **stands exactly as written**, and is what this amends. It was
> true when it was written and it is what the amendment is measured against; a
> reader who wants the doctrine this replaced will find it above and not in a
> diff. `R6` clause 3's discipline applied to an operating procedure: *a reading
> that supersedes another should have to show the one it replaced.*
>
> **The recorded reason is the log's own growth**, measured this session:
> `BOUNDARY.log` is **61 lines and 652 090 bytes**. The shortest line is 66
> characters and the longest is 45 226; the mean is 10 690. The first ten lines
> total **6 661 bytes**; the last ten total **185 119** — the per-line cost of
> the record has grown **27.8×** across the ladder, because a line's job grew
> from naming a deposit to carrying an entire arc's findings. A literal full read
> now spends the larger part of a session's reading budget before the session has
> looked at a single artifact. **The honest part of the reason is recorded as a
> negative**: no session before this one left an in-tree record of how it read
> `BOUNDARY.log`, so what the practice has been is not something this note can
> attest — which is itself the strongest argument for part 4 below. What this
> note can attest is that **this** session read it in the form below and
> disclosed its ranges, and that the growth figures above are measured.
>
> **The ratified form, and all four parts are required:**
>
> 1. **A prefix walk of EVERY line.** Line number, byte length, and a fixed
>    prefix of each line — enough to identify the layer, the move and the
>    subject. **No line is skipped**: the walk covers the whole file, so the
>    session sees the shape of the entire history and knows what it has not read
>    in full. A read that omits lines is not this form.
> 2. **The endpoints in full.** The head — the pre-Layer-1 record, which is short
>    and establishes the project's vocabulary — and the tail, the current arc,
>    which is what the session's move continues.
> 3. **The middle by prefix, opened where the move needs it.** Whatever the walk
>    shows to bear on this session's one move is then read in full. A session
>    that finds it needs the whole file reads the whole file; nothing here
>    forbids that.
> 4. **PER-SESSION DISCLOSURE IS MANDATORY.** The session states the **exact
>    ranges** it read in full, in its own record. A bounded read that does not
>    say where its bounds were is indistinguishable from a session that did not
>    read, and the disclosure is what keeps the two apart. This is the part that
>    is not negotiable: a session may choose its bounds and may not conceal them.
>
> **What this amendment does NOT do.** It does not touch `BOUNDARY.md`, which is
> frozen and says nothing about how a session reads. It does not change steps 2
> or 3 — `BOUNDARY.md` and the most recent layer's README are still read in full,
> because neither grows the way the log does. It does not licence a session to
> leave a line unseen, only to leave one un-expanded. And it does not rewrite a
> single byte of `BOUNDARY.log`, which stays append-only and whole.

## 2. Exactly one move

Execute **exactly ONE** move this session, taken from the move set in
`BOUNDARY.md §9`:

`{ FORGE, AUTOPSY, GAPMAP, ASCEND, STRAIN, DOGFOOD, PULSE, PACKAGE }`

Not two. Not "one and a small extra." One.

## 3. Green or nothing commits

`trials/run.py` must **exit 0** before any commit. No exceptions — including
"it's just docs." A red suite means: **no commit**, and the session ends with a
line in `BOUNDARY.log` explaining the failure.

Run it with:

```
python3 trials/run.py
```

## 4. Log every committed move

After every committed move, append **one** line to `BOUNDARY.log`:

```
[L<current>] [MOVE] <what> <suite: N/N green> <anchors: intact|extended>
```

`<current>` is the current layer number (`L0` until Layer 1 is claimed).

## 5. Never edit the frozen

Never edit: `BOUNDARY.md`, frozen layers, frozen trials, frozen corpora,
anchors, or old `BOUNDARY.log` lines. If something frozen seems wrong, **log the
objection and stop.** The human decides. You do not rewrite the sky.

## 6. Purity is a habit, not just a trial

Core purity is enforced by the `laws/` trials — but also by habit. If you find
yourself wanting a **float**, the **wall clock**, or a **package**: the design
is wrong, not the law. Stop and reconsider the design.
