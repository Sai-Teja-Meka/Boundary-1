# `.github/` — harness scaffolding

> **Note added 2026-08-11 — this file was `.github/README.md` and is now
> `.github/HARNESS.md`. It is a RENAME, by post-close maintenance and not by a
> move.** It carried the old name from the `[L4] [PULSE]` that deposited it
> (`BOUNDARY.log` line 24) until this commit. **Nothing below this note is
> edited**: every byte of the body is as that session wrote it, and the `H1`
> above still names the directory rather than the file, so it stays true.
>
> **The reason is GitHub's landing-page precedence and nothing whatever about
> this file's content.** GitHub resolves a repository's front page in the order
> `.github/` → root → `docs/`, so any file named `README.md` in this directory
> is the page a visitor sees first — ahead of the root `README.md` added
> alongside this rename. **This file was winning the front page by LOCATION and
> not by INTENT.** It is the charter for one CI workflow, addressed to a session
> that is about to change that workflow; it never claimed to introduce the
> project and reads oddly as the thing a stranger meets first. Renaming it is
> the smaller of the two available corrections — the other was to leave the
> repository's front page describing its `.github/` directory.
>
> **Four references to the old path exist and NOT ONE of them may be updated**,
> which is why this rename touches no other file. `BOUNDARY.log` line 24 is
> append-only (`§9.2`) and is walked byte-exactly by `laws/t_rulings.py`;
> `corpora/real-sessions/v1` and `v2` are **frozen** and bound by SHA-256 under
> `§8.8`, checked on every suite run; and the dogfood store those two snapshots
> were cut from is the closed record. **They are not thereby stale.** Each
> records the path this file had at the moment that record was written, which is
> the whole point of a record that cannot be rewritten — a reader who follows one
> of them and finds nothing has learned the true thing, that the file moved, and
> this note is where they land. `.github/workflows/trials.yml` names no README
> and is unchanged.

Added by the `[L4] [PULSE]` session as **sanctioned maintenance**. Nothing in
this directory is frozen, nothing here is a trial, and nothing here carries a
constitutional number. It is the harness around the gate, not part of the gate.

## What is here

| file | what it does |
|---|---|
| `workflows/trials.yml` | runs `python3 trials/run.py` on every open PR's **merge preview** |

## Why it exists

`BOUNDARY.md §9.3` and `CLAUDE.md §3` bind the suite to the **commit**: green or
nothing. A session can honour that on its own branch and still be wrong about the
tree it is about to create, because the merge result is a tree no session ever
ran the suite on.

That is not hypothetical. `BOUNDARY.log` line 19 records it:

> *"the second run of the PULSE whose branch could not merge (PR #7 closed on a
> ledger collision: it was cut from a main lacking PR #6, and laws/t_rulings.py's
> byte-exact append-only prefix forbids resolving a `BOUNDARY.log`/store collision
> in place)."*

Both branches were green. The merge was not. `BOUNDARY.log`,
`BOUNDARY-RULINGS.md` and the dogfood store are strictly append-only ledgers
written by every session, so two sessions in flight collide on all three by
construction — and `t_rulings.py` is the trial that can tell, because it settles
append-only against `git log` rather than against a session's good intentions.

GitHub already builds the merge preview at `refs/pull/N/merge`;
`actions/checkout` takes it by default on the `pull_request` event. So the suite
runs against the tree the merge would produce, and a collision goes **red on the
PR** rather than on the default branch.

## What it deliberately does not do

* **No auto-merge.** `permissions: contents: read`. The workflow cannot merge,
  push, comment, label, or approve.
* **No PR-watching.** It reacts to the `pull_request` event and stops. It does
  not poll, subscribe, or re-run itself.
* **No verdict.** It reports a red suite; a human reads it and decides. §9 gives
  a session one move, and merging is not one of them.

## Two things a later session should know before changing it

* **`fetch-depth: 0` is load-bearing.** `t_rulings.py` walks every committed
  version of each ledger and requires it to be a byte-exact prefix of the file on
  disk. A shallow clone leaves that walk with no history, and the check becomes
  either red for the wrong reason or vacuously green. The workflow asserts the
  precondition in its own step so a vacuous green cannot pass unnoticed.
* **A conflicting PR has no merge preview at all.** If git cannot auto-merge the
  ledgers, `refs/pull/N/merge` does not exist and GitHub reports the conflict
  directly; this workflow is for the merges git *can* perform and that are
  nevertheless wrong. Both failures end in the same place — a human resolves it
  by rebasing onto the current default branch and re-running the suite, which is
  what the reland at `BOUNDARY.log` line 19 did.

There is no run on the default branch. Catching a collision after the merge is
not what this is for, and adding one is a later session's decision, not this
file's assumption.
