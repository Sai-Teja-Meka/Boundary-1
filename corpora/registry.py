"""corpora/registry.py — the catalogue the byte-match law trial iterates.

GENERATED : modules exposing FROZEN_PATH + frozen_bytes() (byte-match law, §8.3).
MURK      : the murk module, additionally exposing GROUND_TRUTH_PATH +
            ground_truth_bytes() (its answer key is frozen and byte-matched too).
REAL      : real-data corpora, exempt from byte-match, bound by SHA-256 checksum
            (the real-data rule, §8.8). Empty from Phase 0 to Layer 4; the
            byte-match trial carried the checksum branch ready the whole time,
            and the `[L4] [PACKAGE]` session filled it with the first entry —
            `corpora/real-sessions/v1`, a frozen snapshot of this project's own
            accumulated dogfood store (`corpora/real_sessions.py` is its loader
            and its scrub; the hyphenated data directory is not importable).

GENERATED currently holds eight: chronicle, sessions, murk, l3stream, l3streamb,
l4stream, l5stream, l6battery.

l6battery is the odd one and is listed deliberately. It is a **query set**, not an
event stream: its substrate is the frozen murk corpus and its answer keys are
derived from murk's frozen ground_truth.json, which is the artifact §8.7 mandates.
It is admitted here because §8.3's byte-match law is what a frozen generator
output needs whether its records are events or queries, and an attainability
arithmetic that rested on a battery which could drift would rest on nothing. It
was frozen by the Layer-6 Stage-A session and **NO Layer-6 gate binds on it**:
trials/ascension/l6/ATTAINABILITY.md computes the arithmetic and
RULING-R7-DRAFT.md awaits human ratification (BOUNDARY.log line 36).

  One consequence of that admission is recorded here rather than left to be
  rediscovered. The FROZEN Layer-5 trial ascension/l5/t_prospection.py::
  trial_one_caller_ingest_advances_next_t_by_exactly_one_on_an_intention_free_
  stream quantifies over this list and reads each member as JSONL, requiring
  l5stream to be the only corpus carrying an `intend` payload. l6battery is a
  single canonical JSON object, so it reads there as ONE line carrying no
  `intend` payload — the theorem that trial asserts stays true and is still
  correctly checked, and the frozen trial is not edited (§9.2). What the seam
  costs is that its `total > 0` guard is satisfied trivially for this member;
  what it would cost to avoid is editing a frozen trial, which is not a trade
  this project makes.

l3stream and l3streamb are both frozen and both scored — l3streamb is the Layer-3
ascension gate's binding corpus and l3stream its ungated diagnostic, per
BOUNDARY-RULINGS.md R1. l4stream is the Layer-4 consolidation corpus, frozen by
the Layer-4 Stage-A attainability session: the chronicle family's grammar
redundancy (1.197 assertions per (entity,key) pair) cannot admit the ratified
footprint gate under any policy, and l4stream supplies the redundancy the gate
presupposes — the arithmetic and the proposed binding are in
trials/ascension/l4/ATTAINABILITY.md and its R4 ruling draft. R4 has since
ratified that binding and Layer 4 is claimed.

l5stream is the Layer-5 prospection corpus, frozen by the Layer-5 Stage-A
attainability session: the `l4stream` world plus an `intend` event kind carrying a
condition AST over a closed, guarded predicate vocabulary, so that satisfaction
points are computable exactly from the frozen bytes with no engine in the loop
(corpora/l5stream/grammar.md). It is scored by trials/ascension/l5/ but **no
Layer-5 gate binds on it**: the arithmetic in that directory's ATTAINABILITY.md
found a constitutional collision between §5 L5's identity gate and R2's
strictly-below obligation, and RULING-R5-DRAFT.md awaits human ratification.

  Note added 2026-08-01 ([L5] [PULSE]). The two sentences above were true when
  written and are no longer, and this is where they stop. R5 is ratified and
  settles the READING (an identity clause discharges R2 obligation 1 by an
  exhibited attainment; a minimizing clause is read direction-aware and over the
  gate's conjunction); R6 clause 1 then binds BOTH sides of the Layer-5 gate --
  ascension and humility together -- to corpora/l5stream, and R6 clause 4 rules
  its budget_cap = raw_cells // 4 = 45638. Layer 5 is CLAIMED (BOUNDARY.log line
  32): the gate is cleared on this corpus at trigger-precision 1000, trigger-
  recall 1000, dup-fire 0, miss 0, F 1000 against 980, B 1000, at 250 permille.
  Nothing about the corpus itself moved -- same seed, same bytes, same grammar --
  and l5stream has no ungated diagnostic family in the R1-clause-5 shape, because
  no other frozen corpus carries an intend payload at all (R6 clause 1), so on
  them every Layer-5 measure is undefined rather than low.

  Note added 2026-08-01 ([L5] [ASCEND], Layer-6 Stage A ROUND 2). GENERATED now
  holds NINE: corpora/l6batteryb — battery-b — joins it, and the header's
  "currently holds eight" stops holding here rather than being rewritten.
  battery-b is
  the round-2 artifact and it exists because of a limit round 1 MEASURED on
  l6battery: §8.7 injects every murk defect by visible construction, so a
  stream-only rule recovers each family exactly and l6battery's n_neg > 0 held
  only RELATIVE TO the declared latest-wins reading (a first-wins reader would
  have answered its whole commitment class correctly and taken AUROC with it).
  battery-b removes that: its forcing region is 100 mirror pairs whose two
  members are observationally identical and whose truths sit at opposite ends of
  their chains, with the resolving coin WITHHELD at generation — the stream is
  byte-identical under the coin's complement — so n_neg = 100 is a THEOREM for
  every committing reader definable from the stream. It is one canonical JSON
  object carrying the substrate, the answer key and the query set together,
  because the guarantee is a joint property of the three and three separately
  byte-matched files could be paired across generations and lose it. The l6battery
  seam recorded above applies to it identically (one line, no `intend` payload,
  the frozen Layer-5 theorem still true and still checked).

  NO LAYER-6 GATE BINDS ON EITHER ARTIFACT. trials/ascension/l6/ATTAINABILITY-B.md
  computes the round-2 arithmetic and trials/ascension/l6/RULING-R7-DRAFT.md
  asks a human to bind battery-b and to DEMOTE l6battery to an ungated
  diagnostic; appending a ruling is what freezes, and this session does not
  append, so the demotion is proposed here and executed at ratification.

  Note added 2026-08-02 ([L5] [RULING], R7 recorded). The paragraph above was
  true when written and this is where it stops. R7 is ratified and appended, and
  it does both things that paragraph left to a human. Clause 1 binds BOTH sides
  of the Layer-6 gate -- ascension and humility together, for R6 clause 1's
  reason -- to corpora/l6batteryb, where the upper side is EXHIBITED (a
  confidence assignment reading structural evidence only, at Brier 23 / ECE 0 /
  AUROC 976 / F 955 / B 1000 against <=40 / <=30 / >=900 / >=950 / =1000) and no
  named capability-free policy clears the conjunction. AND IT DEMOTES
  corpora/l6battery TO AN UNGATED DIAGNOSTIC -- the FOURTH substrate kill, after
  l3stream (R1 clause 1) and the chronicle family (R4 clause 1), and the first
  performed on an artifact this project froze ONE SESSION EARLIER. The cause is
  round 1's own measurement, recorded verbatim in the entry: n_neg > 0 held there
  FOR THE DECLARED READING and not against an arbitrary reader, because §8.7
  injects every murk defect by visible construction and a stream-only rule
  recovers each family exactly -- on murk, evidence that ranks also resolves.
  battery-b replaces that proviso with a theorem: its forcing region is 100
  mirror pairs whose members are observationally identical, the resolving coin is
  withheld, and the stream is byte-identical under the coin's complement, so
  n_neg = 100 for EVERY committing reader definable from the stream.

  NOTHING ABOUT EITHER ARTIFACT MOVED: same seeds, same bytes, same generators,
  same trials. A demotion is a change of AUTHORITY and not of bytes (R4 clause
  1's form, which kept chronicle and murk), so trials/ops/l6/t_l6battery.py and
  trials/ascension/l6/t_attainability.py keep computing and keep running green,
  and what l6battery remains is on the record: the artifact that first gave §3.4
  a denominator at all, and the diagnostic against which battery-b's arithmetic
  is read. laws/t_rulings.py records the demotion in its own structure -- the six
  battery-b constants carry R7 beside their §5 L6 clause, the six l6battery
  copies carry the §5 clause and NO ruling -- and a registry edit that gave them
  one back turns that file red.

  Note added 2026-08-03 ([L6] [ASCEND], Layer-7 Stage A). GENERATED now holds
  TEN: corpora/l7compose joins it, and the header's "currently holds eight" and
  the "now NINE" note above both stop holding here rather than being rewritten.
  It exists because of a limit this session MEASURED across every other member
  of this list. §5 L7's novelty clause is *"provably never-stored"*, so a gate
  citing it can only bind where some query's correct answer is NOT in the
  stream; and across 85 954 answerable queries drawn from the frozen batteries
  these artifacts already carry — chronicle, sessions, murk, l3stream,
  l3streamb, l4stream, l5stream, l6battery, l6batteryb, and §8.8's
  real-sessions/v1 — NOT ONE answer is absent from its own stream. §8.7's *dirt
  is always paired with the answer key* is exactly why: an answer key that names
  the t's it touches cannot force a composition. So on every existing artifact
  the generation-required class is EMPTY, tagging's denominator is empty, and a
  gate citing it measures nothing. That is the FIFTH SUBSTRATE KILL — after
  l3stream (R1 clause 1), the chronicle family (R4 clause 1) and l6battery (R7
  clause 1) — and it is the first that falls on the WHOLE existing stock rather
  than on one artifact. NOTHING IS DEMOTED and no byte moves: nothing here was
  ever a Layer-7 candidate, so what is recorded is a refusal to bind, in the
  form R4 clause 1 used for the chronicle family.

  corpora/l7compose is what that forces: a closed compositional grammar with a
  WITHHELD ITEM. A compound is formed from two components by two `part`
  assertions, a declared rule determines its `profile` from their material, and
  for half the mirror pairs the generator emits that profile while for the other
  half it withholds it — under a BALANCED COIN, with both members asked by the
  same cue in the same shape. So the class is not readable from the query
  (Theorem 1: every labeller that does not consult the store mislabels exactly
  one member of every pair, exhibited against a bench of six), the composed item
  is provably never stored (Theorem 2: exhaustive canonical-byte comparison
  against all 12 000 payloads), and the two members compose to the SAME item but
  for its `entity` field, so the value is never the signal. It also carries the
  three-generation ladder §6's mandatory self-pollution strain will stand on,
  with lineage depth decidable from the frozen bytes.

  NO LAYER-7 GATE BINDS ON IT. trials/ascension/l7/ATTAINABILITY.md computes the
  arithmetic and trials/ascension/l7/RULING-R8-DRAFT.md asks a human to bind it;
  appending a ruling is what freezes, and that session does not append. The
  l6battery seam recorded above applies to this member identically (one line, no
  `intend` payload, the frozen Layer-5 theorem still true and still checked).

  Note added 2026-08-03 ([L6] [RULING], R8 recorded). The paragraph above is
  where "NO LAYER-7 GATE BINDS ON IT" stops holding. A human ratified
  RULING-R8-DRAFT.md and a RULING session appended it as R8, as drafted, so it
  does what that paragraph left to a human. Clause 1 binds BOTH sides of the
  Layer-7 gate -- ascension and humility together, for R6 clause 1's reason --
  to corpora/l7compose, where the upper side is EXHIBITED (a class-E policy
  reading the stream and its own lineage ledger, at validity = novelty =
  tagging = 1000, promotion 0 at all three rungs, F 1000 against 950, ECE 0
  against 40, B 1000) and no capability-free policy clears more than three of
  the seven clauses.

  AND THE SAME CLAUSE RECORDS THE FIFTH SUBSTRATE KILL described above, with its
  cause carried verbatim -- 85 954 answerable queries, not one answer absent
  from its own stream -- as a REFUSAL TO BIND and not a demotion. The difference
  matters in this file: nothing here was ever a Layer-7 candidate, so no member
  of GENERATED or REAL loses an authority it had, none joins l6battery as a
  demoted diagnostic, and the entry for every one of them is unchanged. What
  records the refusal instead is laws/t_rulings.py's
  trial_the_refused_stock_cannot_acquire_a_layer_7_binding: the eight §5 L7
  constants must cite R8, must name corpora/l7compose as the substrate they bind
  on, and must name NO member of the refused stock -- so a registry edit that
  bound one of these artifacts reopens a kill a human ruled on, and goes red
  instead. It is the converse of the re-promotion check R7 clause 1 needed, in
  the direction a refusal points.

  NOTHING ABOUT ANY ARTIFACT MOVED: same seeds, same bytes, same generators,
  same trials, and l7compose's own two theorems were trials before the entry
  existed. R2's standing order still puts trials/humility/l7/ with its mandatory
  IMPOSSIBILITY.md, trials/inheritance/l7/, §6's mandatory Layer-7
  self-pollution strain and the engine AFTER this entry, and none of them exists.

Note added 2026-08-08 ([L7] [ASCEND] layer-8 stage A) -- l8describe joins, and
it is the first member of this list that is NOT one object.

  corpora/l8describe is the first Layer-8 artifact and BOUNDARY-HIGH.md §3 says
  what one IS: a TRIPLE, of which only the first member is a corpus in §8's
  sense. The frozen event stream (seed 11011, 3200 events) is an ordinary §8
  corpus and byte-matches like every other member here. The frozen query set and
  its declared class table ship in the SAME canonical object, for l6batteryb's
  reason carried forward -- the guarantees are a JOINT property and three
  separately byte-matched files could be paired across generations while every
  individual check stayed green. The third member, the FROZEN DERIVATION
  PROCEDURE, is trials/_l8derive.py and is not in this directory at all: it is
  committed source, engine-free, mapping (the stream, an engine's ingestion
  trace, an engine's canonical snapshot) to the expected answer, because a
  self-description's correct answers are a function of the ENGINE UNDER TEST and
  not of frozen bytes, so §8.3 cannot reach them for want of a seeded generator
  for an engine's behaviour. THE ANSWER KEY IS A PROCEDURE AND NOT A TABLE: it
  is recomputed every run and its canonical bytes carry a recorded sha256 that
  trials/ops/l8/t_l8describe.py re-derives and compares. What this list gets is
  the byte-match law over the stream and the class table, unchanged and
  unrelaxed; what it does not get, and what §8 has no doctrine for, is the key.

  NO LAYER-8 GATE BINDS ON IT. trials/ascension/l8/ATTAINABILITY.md computes the
  arithmetic and RULING-R9-DRAFT.md awaits human ratification -- the same
  sentence l5stream, l6battery and l7compose each carried at their own Stage A,
  and it is true here for the same reason: R2's standing step puts the ruling
  between the arithmetic and any authority. The artifact also freezes its
  DECLARED SUBSTRATE CONFIGURATION (budget_cap = raw_cells // 3 = 5313), which
  no earlier member of this list does, because two properties a Layer-8 gate
  needs -- which questions are forced, and which questions no single field
  carries -- turn out to be properties of the (artifact, engine, cap) triple and
  not of the bytes. That is the Stage-A session's central finding and it is why
  the configuration is frozen beside the stream rather than chosen by a caller.

Note added 2026-08-08 ([L7] [RULING] R9 recorded) -- where "NO LAYER-8 GATE BINDS
ON IT" stops holding, and it stops holding for both sides at once.

  BOUNDARY-RULINGS.md R9 clause 1 binds BOTH sides of the Layer-8 gate --
  ascension AND humility -- on corpora/l8describe, in one clause, for R6 clause
  1's reason. AND ITS DECLARED SUBSTRATE CONFIGURATION IS PART OF WHAT IS BOUND:
  budget_cap = raw_cells // 3 = 5313 is ruled by the same clause, so the
  paragraph above stops being a note about how the artifact was built and becomes
  a term of the binding. R9 clause 6 is why: §3's fourth constraint -- a class
  must contain questions no field carries -- is discharged AGAINST A DECLARED
  SUBSTRATE CONFIGURATION and never by an artifact alone, because at Layer 8 the
  properties a gate needs are properties of the (artifact, engine, cap) triple.

  Six of Layer 8's seven threshold cells are ratified by R9 clause 2 and live in
  trials/_l8tasks.py and laws/t_rulings.py's registry. THE SEVENTH IS REFUSED by
  clause 3: no Layer-8 clause may cite AUROC, because a correct describer never
  answers where it would be wrong, so a non-empty negative class is a property of
  a bad engine and never of these bytes -- which means this artifact is not
  disqualified by the refusal and no artifact could have avoided it.

  NOTHING IS DEMOTED AND NO BYTE MOVES: no member of this list loses an authority
  it had, the generator is untouched, the byte-match law over the stream and the
  class table is unchanged, and every trial that scores it keeps running. What
  l8describe gained is authority.

Note added 2026-08-09 ([L8] [ASCEND] layer-9 stage A) -- l9birth joins, and it is
the first member whose third member is TWO files.

  corpora/l9birth is the Layer-9 artifact and it is a TRIPLE in the same sense
  l8describe is, with the third member SPLIT for the reason
  trials/ascension/l9/PRE-READ.md §2.3 gives: at Layer 9 two different things
  are needed, a DERIVATION (what the successor should be, derived from the
  emitter's own snapshot) and a CONFORMANCE HARNESS (what a successor does),
  and only the first is an answer key and only the first can be hashed as one.
  So trials/_l9derive.py carries the recorded sha256 and trials/_l9build.py --
  the total, engine-free constructor that turns an emitted specification into a
  functioning Layer-1 engine -- carries none. The frozen event stream (seed
  12027, 2400 events in SIX declared epochs) byte-matches like every other
  member here, and the two declared tables -- the FUEL POPULATION (six
  cumulative prefixes, each with its own declared cap = raw_cells // 3) and the
  SUCCESSOR SPECIFICATION (eight fields, each declaring how it is exhibited) --
  ship in the same canonical object for l6batteryb's joint-property reason.

  IT CARRIES `intend` PAYLOADS, AND THAT IS THE POINT. The seam recorded above
  for l6battery applies identically in FORM -- one canonical line, so the frozen
  Layer-5 theorem's JSONL scan sees no `intend` payload and stays true and still
  correctly checked -- but this member does not rest on that accident. Fifteen
  intentions are inside its stream, every one readable and NONE satisfiable, so
  what the frozen theorem protects is asserted directly by
  trials/ops/l9/t_l9birth.py::trial_no_intention_fires_so_one_caller_ingest_
  advances_t_by_exactly_one: nothing fires on any fuel, `next_t` is the caller
  stream's own length, and `f = 0` is measured rather than inferred from a file
  shape. They are here because PRE-READ §4.3 records that the `lost_kind`
  divergence has been measured on the dogfood triple and on nothing else --
  l8describe has the census class and no intentions, l5stream the intentions and
  no census class -- and that an artifact carrying BOTH would be the first to
  reach it. This one carries both, and the divergence is measured: `read(t)`
  returns every intention byte-exact while the reachable fold does not see one.

  NO LAYER-9 GATE BINDS ON IT. trials/ascension/l9/ATTAINABILITY.md computes the
  arithmetic and RULING-R10-DRAFT.md awaits human ratification -- the same
  sentence l5stream, l6battery, l7compose and l8describe each carried at their
  own Stage A, and true here for the same reason: R2's standing step puts the
  ruling between the arithmetic and any authority, and BOUNDARY-HIGH.md §2.4
  clause 2 puts each of Layer 9's five deferred numbers at this Stage A while
  R9 clause 7 records that a Layer-8 ruling does not reach them.

Note added 2026-08-09 ([L8] [RULING] R10 recorded) -- where "NO LAYER-9 GATE
BINDS ON IT" stops holding, and it stops holding for both sides at once. It is
the LAST time this sentence is retired for any member of this list.

  BOUNDARY-RULINGS.md R10 clause 1 binds BOTH sides of the Layer-9 gate --
  ascension AND humility -- on corpora/l9birth, in one clause, for R6 clause 1's
  reason. AND THREE DECLARED THINGS ARE PART OF WHAT IS BOUND, not context for
  it: the FUEL POPULATION, the SUCCESSOR SPECIFICATION and the substrate
  configuration budget_cap = raw_cells // 3 per fuel, ruled by the same clause
  for R6 clause 4's reason and taken at //3 and not //4 because at //4 the engine
  sheds chains and all 40 entities are damaged. So the two paragraphs above stop
  being notes about how this member was built and become terms of the binding.

  All five of Layer 9's cells are ratified by R10 clause 2 in SIX numbers --
  §2.3's lineage/promotion cell states two -- and they live in trials/_l9tasks.py
  and laws/t_rulings.py's registry, each row citing R10 and nothing else. NONE IS
  REFUSED, which is the first ruling in four that can say so, and the entry
  states the price of that in its own text: the gate is ONE CLAUSE WIDE, four
  cells being identities any functioning Layer-1 engine attains for free, so the
  whole discriminating burden falls on emission groundedness -- carried there by
  the varying-core theorem these bytes were built to make true.

  TWO CLAUSES ARE ABOUT THESE BYTES IN PARTICULAR. Clause 5 rules the DECLARED
  READING on the `lost_kind` divergence recorded above, which this member is the
  first frozen artifact to reach, and prices the declaration at the rival
  reading's 562. Clause 3 rules that the frozen Layer-1 battery reaches a
  successor AS NUMBERS AND NOT AS TRIAL FUNCTIONS, which is what makes the
  conformance denominator this artifact declares applicable at all.

  NOTHING IS DEMOTED AND NO BYTE MOVES: no member of this list loses an authority
  it had, the generator is untouched, the byte-match law over the stream and both
  declared tables is unchanged, and every trial that scores it keeps running.
  What l9birth gained is authority.

Nothing is edited; a corpus is retired only by ceasing to gate on it, never by
changing its bytes.

Each REAL entry is: {"name": str, "path": str (absolute), "sha256": hex str}.

Note added 2026-08-07 ([L7] [PACKAGE]) — why REAL is STILL one entry.
  Nothing below is corrected and no byte moves; this records a REFUSAL, because
  after five more claimed layers a reader is entitled to ask why the REAL family
  did not grow. `[L7] [PACKAGE]` repeated v1's freeze procedure at current scale
  — the store is 50 events now against v1's 25, and it carries a SECOND declared
  kind (3 `intend` payloads, the first intentions any REAL corpus would have
  held) — and the freeze STOPPED where v1's own README says a freeze stops: the
  scrub found one thing, and *"a finding stops a freeze and a human decides."*
  The finding is v1's OWN corpus checksum, quoted in full inside the [L4]
  [PACKAGE] summary that recorded the freeze — a true positive of the `long_hex`
  pattern and a false positive of its purpose, and not a session's to wave away.
  The whole record, with the numbers v2 would have had and the second cost a
  freeze would carry, is corpora/real-sessions/V2-FREEZE-STOPPED.md;
  trials/ops/packaging/t_real_sessions_v2.py keeps it true on every run.

Note added 2026-08-11 ([L9] [PACKAGE]) — REAL IS TWO ENTRIES, and the note above
  is where the refusal stops. Nothing above is corrected and no byte of v1 moves;
  the sentence that changes is only the count. BOUNDARY-RULINGS.md R11 disposed
  of the scrub finding by POLICY (clause 1), pinned the Layer-7 seam a freeze
  would otherwise have moved (clause 2), ratified the stop itself as correct
  conduct (clause 4), and UNBLOCKED the freeze without executing it (clause 6),
  naming the cut the final PACKAGE's sixth deliverable. This is that cut.
  corpora/real-sessions/v2 is 66 events, 935 397 bytes, sha256 5e817e2b, cut
  from the store as this session found it — the same procedure, re-run, with the
  scrub as a GATE: 0 findings in 935 397 bytes, SCRUB_PATTERNS untouched. Had it
  found anything the freeze would have stopped again under clause 4.
  REAL is derived from real_sessions.real_entries(), so it grew by declaring
  VERSIONS and by nothing else, and laws/t_corpora_bytematch.py's checksum branch
  now binds two files where it bound one. v1 is NOT retired: it keeps its bytes,
  its checksum, its registry entry and every published number measured on it, and
  trials/_l7tasks.py reads it BY NAME per R11 clause 2 so the frozen Layer-7
  survey still sees 25 events and still totals 85 954.
"""

from corpora import real_sessions
from corpora.chronicle import generator as chronicle_gen
from corpora.l6battery import generator as l6battery_gen
from corpora.l6batteryb import generator as l6batteryb_gen
from corpora.l7compose import generator as l7compose_gen
from corpora.l8describe import generator as l8describe_gen
from corpora.l9birth import generator as l9birth_gen
from corpora.sessions import generator as sessions_gen
from corpora.murk import generator as murk_gen
from corpora.l3stream import generator as l3stream_gen
from corpora.l3streamb import generator as l3streamb_gen
from corpora.l4stream import generator as l4stream_gen
from corpora.l5stream import generator as l5stream_gen

GENERATED = [chronicle_gen, sessions_gen, murk_gen, l3stream_gen, l3streamb_gen,
             l4stream_gen, l5stream_gen, l6battery_gen, l6batteryb_gen,
             l7compose_gen, l8describe_gen, l9birth_gen]

MURK = murk_gen

REAL = real_sessions.real_entries()
