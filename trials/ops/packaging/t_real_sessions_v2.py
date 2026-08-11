"""ops/packaging — the `real-sessions/v2` freeze that was ATTEMPTED and STOPPED.

`[L7] [PACKAGE]` repeated `v1`'s freeze procedure at current scale and the scrub
found something, so the freeze stopped where `v1`'s own README says a freeze
stops: *"a finding stops a freeze and a human decides."*
`corpora/real-sessions/V2-FREEZE-STOPPED.md` is the decision record.

A stop that is only a paragraph is a stop somebody can walk past. What this file
does is make the three things a human's decision rests on **checked on every
suite run**, so none of them can go stale, drift, or be quietly resolved by a
later session:

1. **the finding is still exactly what the record says it is** — one scrub hit,
   family `long_hex`, and the match is `v1`'s own recorded corpus checksum
   sitting in the `[L4] [PACKAGE]` summary that froze it. If it ever becomes two
   findings, or a different family, or a string that is genuinely a secret, the
   decision in front of the human is a different decision and this goes red;
2. **no `v2` was frozen** — `VERSIONS`, `REAL` and the version directories all
   still say one, so a later session cannot land the freeze without landing the
   ruling;
3. **§3's arithmetic** — freezing a `v2` moves `trials/_l7tasks.py`'s surveyed
   population, because a **frozen** Stage-A fixture reads the REAL corpus through
   a late-bound `LATEST`. The delta is asserted as a formula rather than as a
   number, because the store grows every session and the seam does not.

Nothing here gates a score, declares a gate constant, or touches a frozen
artifact. It is the record of a refusal, kept true.

---

**Dated note, 2026-08-10 — `BOUNDARY-RULINGS.md R11`.** The refusal has been
**ruled on**, and this file is advanced **one step and not weakened**: every
assertion above that is still true is still made, and what changes is that two
of them now read the other way round because the thing they measured has been
repaired rather than merely recorded.

* **1 is inverted, and that is the remedy.** `R11` clause 1 declares the
  **checksum-in-summary policy** — a checksum written into session-summary prose
  is written at **eight** hex characters, uniformly and forward-binding on every
  `remember` — and brings the one historical lapse under the same decision that
  already governed its two siblings. So the scrub over the committed store now
  finds **nothing**, and this file asserts that instead. The historical finding
  is *not* erased: `V2-FREEZE-STOPPED.md` still records it in full, and this file
  still requires that record to name the family, the match and the store `t`. A
  repair in the store is not a deletion from the record.
* **2 is unchanged.** `R11` clause 6 **unblocks** the freeze and does **not
  execute** it, so no `v2` was frozen and the trial that says so stands exactly
  as written. The session that cuts one is the session that advances it.
* **3 is unchanged in arithmetic and gains a shape check.** `R11` clause 2 rules
  **PIN**: `trials/_l7tasks.py::_substrate_rows` reads `payloads("v1")`
  explicitly. Today `LATEST` *is* `"v1"`, so the pinned call and the late-bound
  one return the same list — which is exactly what made the seam invisible when
  the fixture was written. The delta arithmetic is therefore kept **and** the
  call site is read by `ast`, so a diff that restores the default goes red on the
  **shape**, in the session that writes it, and not later on a number that has
  not moved yet.
* **Two trials are added**, both for holdings that would otherwise be prose: that
  `SCRUB_PATTERNS` is **untouched** (clause 3's third refusal — *fix or withdraw,
  never relax* — has teeth and not only a sentence), and that `R11` **carries
  the evidence verbatim** from `V2-FREEZE-STOPPED.md` in both directions, so the
  ruling and the record it rests on cannot drift apart.

`trials/laws/t_rulings.py::trial_the_r11_remedies_stay_applied_and_r11_declares_no_gate`
requires the trials below to exist under these names, so a rename cannot quietly
leave an applied remedy unenforced.

---

**Dated note, 2026-08-11 — `[L9] [PACKAGE]`. THE FREEZE HAS RUN**, and this file
advances the **one** assertion its own note above reserved for the session that
cut a `v2`: *"the session that cuts one is the session that advances it."* Every
other assertion in this file is unchanged, and three of them are now stronger
because they are measured against a second version rather than against none.

* **`trial_no_v2_was_frozen_and_the_record_says_why` becomes
  `trial_the_v2_freeze_ran_under_r11_and_the_record_says_why`.** What it asserted
  — that no `v2` existed and that the record said why — was true for exactly as
  long as `R11` clause 6 held the cut back. It now asserts the other side of the
  same fact: `VERSIONS == ("v1", "v2")`, `REAL` carries two entries, the version
  directories are `v1` and `v2`, **`v1` is untouched**, and the record still says
  why the freeze was late. The stop is not erased by being lifted.
* **The scrub trial is unchanged in text and changed in weight.** It asserted
  that the scrub over the committed store finds nothing; that was `R11` clause
  1's remedy holding, and it is now also **the gate the freeze passed**. Clause
  6(1) makes the two the same measurement: had this trial's condition failed on
  the store as this session found it, there would be no `v2`.
* **The pinned-survey trial gains the fact it was written for.** Until today
  `LATEST` *was* `"v1"`, so a pinned fixture and a lucky one were
  indistinguishable by value and the `ast` shape check was the only thing that
  could tell them apart. With `v2` frozen, `LATEST` is `"v2"` and the two
  readings **differ**: the trial now asserts that the survey still reads 25
  events and still totals 85 954 *while a version it does not name exists*, which
  is `R11` clause 2's *by law and not by luck* stopping being a promise.
* **One trial is added**, for the half of fuel-by-construction `v1` never had:
  `v2` carries a second declared kind, and `t_real_sessions.py`'s loop checks the
  `session_summary` grammar only. `trial_the_second_declared_kind_is_fuel_by_construction`
  checks the `intend` half, per version, so no future version can add a kind and
  be frozen on an unchecked one.

`REFUSED_STOCK` is extended by nothing and `85 954` does not move — clause 6(3)'s
two prohibitions, and both are asserted below rather than promised here.
"""

import ast
import json
import os
import re

from _harness import PROJECT_ROOT, require, require_equal
from corpora import canon, real_sessions, registry

import _l7tasks

RECORD = os.path.join(PROJECT_ROOT, "corpora", "real-sessions",
                      "V2-FREEZE-STOPPED.md")
STORE = os.path.join(PROJECT_ROOT, "shell", "dogfood", "store", "store.json")

# The finding, as the record states it. A bare count would match a different
# finding of the same size, so the family and the match are both pinned.
FINDING_FAMILY = "long_hex"
FINDING_MATCH = real_sessions.manifest("v1")["sha256"]
FINDING_MOVE = "[L4] [PACKAGE]"

# `trial_no_frozen_artifact_carries_a_generation_required_query` asserts this,
# and `R8` clause 1 records it as the fifth substrate kill's own population.
SURVEYED_ANSWERABLE = 85954

# `R11` clause 1's policy, as a number. The forward convention is EIGHT hex
# characters; what it governs is a full-length run, which is what `long_hex`
# matches. Both are pinned here because the policy is the pair: a rule with no
# threshold cannot say what it governs, and a threshold with no rule is the
# instrument the third refusal forbids narrowing.
POLICY_HEX_CHARS = 8
LONG_HEX_PATTERN = r"\b[0-9a-f]{32,}\b"

# The three checksums the `[L4] [PACKAGE]` decision names. Two were already short
# when it was written; the third is the lapse `R11` clause 1 brings under the
# same decision. All three are now at or below the policy's eight characters.
DECISION_CHECKSUMS = ("ee9529c5", "be595ec1", "595851e")

# The call site `R11` clause 2 pins, read by `ast` rather than by string search:
# the point of the clause is a SHAPE, because the value has not moved.
PINNED_SURVEY_FILE = os.path.join(PROJECT_ROOT, "trials", "_l7tasks.py")
PINNED_VERSION = "v1"

RULINGS = os.path.join(PROJECT_ROOT, "BOUNDARY-RULINGS.md")

# `R11`'s carriage, by construction. Every fragment below occurs in BOTH
# `V2-FREEZE-STOPPED.md` and `R11` — the entry quotes the record rather than
# summarizing it, so a reader of the ruling never has to take a later session's
# word for what the record said. Compared on whitespace-normalized text with
# blockquote markers stripped, because markdown wraps and a quotation re-wrapped
# to a different column is still the same sentence.
CARRIED = (
    # the one match in 601 257 bytes
    "**The match is `v1`'s own corpus checksum.** It is not a credential, not a "
    "host, not a path, not a person: it is this repository's own published "
    "number, printed in `v1/MANIFEST.json`, in `v1/README.md`, in "
    "`packaging/README-public.md` and in `BOUNDARY.log`. It is a **true positive "
    "of the pattern and a false positive of the purpose**, and it is exactly one "
    "of them in 601 257 bytes.",
    # the lapsed line
    "**The sharpest detail is the inconsistency, not the string.** That one "
    "decision names three checksums and **shortens two of them** — `be595ec1` (8 "
    "chars) and `595851e` (7) — and writes the third in full. So the corpus does "
    "not carry a habit; it carries one line where a habit lapsed. And the "
    "session that wrote that line is the session that wrote the scrub.",
    # the 85 954-to-85 979 drift, both halves
    "**The finding it would go red on is not the finding it is measuring.** The "
    "same instrument reads `absent = 0` on the live 50-event store — measured, "
    "not assumed — so `v2` falls squarely inside `R8` clause 1's refused class "
    "and forces no composition. What would move is the *population*, not the "
    "*property*: the fifth substrate kill is unshaken and the trial that guards "
    "it would fail for a reason its own docstring does not name",
    "`trial_no_frozen_artifact_carries_a_generation_required_query` asserts "
    "`require_equal(total, 85954)` on the surveyed answerable population, and "
    "the total becomes `85954 − 25 + |v2|`. At the 50 events measured above that "
    "is **85 979**, and the suite goes red.",
    # the freeze procedure the stop obeyed, which clause 4 ratifies
    '*"The scrub **reports**; it never edits. A finding stops a freeze and a '
    'human decides — the same discipline §9 applies to a frozen artifact '
    'anywhere else. Had it found something, this file would say what was removed '
    'and the event count would not be 25."*',
    # clause 3's three refusal reasons, carried into the ruling's own table
    "a frozen corpus is immutable forever (§9.2). Freezing over a live scrub "
    "finding is the one irreversible move on this list",
    '*"the scrub reports; it never edits"*, and a corpus that dropped an event '
    "would not be the snapshot the whole transfer tier's honesty rests on",
    "relaxing the instrument to admit the finding. This repository's whole "
    "discipline is the other way round: **fix or withdraw, never relax** — "
    "`BOUNDARY.log` counts twenty-two engine-breaking findings under that rule",
)


def _store_payloads():
    """The committed dogfood store's events, in ingest order — the freeze's input."""
    with open(STORE, "r", encoding="utf-8") as fh:
        body = json.load(fh)["body"]
    return [record["payload"] for record in body["events"]]


def _record_text():
    with open(RECORD, "r", encoding="utf-8") as fh:
        return fh.read()


def _rulings_text():
    with open(RULINGS, "r", encoding="utf-8") as fh:
        return fh.read()


def _rulings_module():
    """`laws/t_rulings.py`, loaded the way `run.py` loads it.

    Read rather than imported by path so the registry this file checks is the
    same object the law trial enforces, and not a copy of its literals.
    """
    import run
    return run._load_module(os.path.join(run.HERE, "laws", "t_rulings.py"))


def _flat(text):
    """Whitespace-normalized, blockquote markers stripped.

    Markdown wraps, and a quotation re-wrapped to a different column is still the
    same sentence — the normalization `t_catalog.py` uses, for the same reason.
    """
    return " ".join(re.sub(r"(?m)^\s*>\s?", "", text).split())


# ---- 1. the finding, and the policy that disposed of it --------------------

def trial_the_scrub_over_the_committed_store_finds_nothing_under_r11_clause_1():
    """`R11` clause 1's remedy, re-measured. The inversion of what stood here.

    Until 2026-08-10 this trial required the scrub to find **exactly one** thing
    and pinned its family and its match, because a stop nobody re-runs is a claim
    somebody made once. `R11` clause 1 disposed of that finding by POLICY — a
    checksum in session-summary prose is written at eight hex characters,
    uniformly — so what must now be true is the other side of the same
    measurement: the scrub finds **nothing**.

    Stated over PROPERTIES and not over counts, exactly as the original was: the
    store gains an event every session this project remembers itself, so an
    assertion on its size would be an assertion about how often the ritual ran.
    And it is **forward-binding, which is the whole point of ruling a policy
    rather than a disposition**: a later session that writes a full-length
    checksum into any summary turns this red, and the blocker `R11` cleared
    cannot come back quietly.
    """
    payloads = _store_payloads()
    text = canon.encode_jsonl(payloads).decode("utf-8")
    findings = real_sessions.scrub_report(text)

    require_equal(len(findings), 0,
                  "the scrub over the committed store finds %d thing(s): %s. "
                  "R11 clause 1 brought the store under the checksum-in-summary "
                  "policy and this is where the policy is kept — a finding here "
                  "means a session wrote something into a summary that a corpus "
                  "cut from this store must not carry, and the v2 freeze is "
                  "blocked again until a human disposes of it"
                  % (len(findings),
                     ", ".join("%s=%r" % (f["family"], f["match"])
                               for f in findings)))
    require(FINDING_MATCH not in text,
            "v1's full corpus checksum is back in the committed store. R11 "
            "clause 1 brought the one lapsed line under the same decision that "
            "already governed its two siblings; restoring it to full length "
            "reopens the finding that stopped the v2 freeze")


def trial_the_historical_finding_is_still_recorded_where_it_happened():
    """A repair in the store is not a deletion from the record.

    `R11` clause 1 changed a **length** in the dogfood store. It changed nothing
    in `V2-FREEZE-STOPPED.md`, which still states the finding in full — the
    family, the match, the store `t` and the byte count it was found in — under a
    dated note that says where the document stops holding. This trial is what
    keeps those two facts from collapsing into one: the store is clean **and**
    the reason it had to be cleaned is still on the record, at full length, in
    the document that found it.
    """
    flat = _flat(_record_text())
    require(FINDING_FAMILY in flat,
            "V2-FREEZE-STOPPED.md no longer names the family of the finding")
    require(FINDING_MATCH in flat,
            "V2-FREEZE-STOPPED.md no longer carries the match in full. The store "
            "was repaired; the record was not, and must not be — a ruling that "
            "erased the evidence it was taken on would leave a remedy nobody "
            "could audit")
    require("R11" in flat and "UNBLOCKED" in flat,
            "V2-FREEZE-STOPPED.md carries no dated note naming the entry that "
            "disposed of its finding, so a reader of the record cannot find the "
            "ruling from the document the ruling is about")


def trial_the_scrub_instrument_is_untouched_by_r11_clause_1():
    """Clause 3's third refusal, with teeth rather than only a sentence.

    *"Narrow `long_hex` so it does not match"* was one of the three shortcuts a
    session was refused, and it is the one a later session could take in a diff
    of two characters. `R11` clause 1 disposes of the finding by bringing the
    store to where this instrument already pointed, and the instrument does not
    move — so this trial pins it: the family, the threshold, the stated reason,
    and the full set of families beside it.

    **Fix or withdraw, never relax.** A widened threshold here would make every
    future freeze cheaper by making the scrub blinder, which is the trade this
    repository has refused thirty-three times.
    """
    families = dict((family, (pattern, why))
                    for family, pattern, why in real_sessions.SCRUB_PATTERNS)
    require(FINDING_FAMILY in families,
            "SCRUB_PATTERNS no longer declares a %r family" % (FINDING_FAMILY,))
    pattern, why = families[FINDING_FAMILY]
    require_equal(pattern, LONG_HEX_PATTERN,
                  "the long_hex pattern changed. R11 clause 3 keeps the third "
                  "refusal — relaxing the instrument to admit the finding — and "
                  "clause 1's remedy is only a fix while the instrument it is "
                  "measured against holds still")
    require("32+ hex run" in why,
            "the long_hex family no longer states its reason")
    require_equal(sorted(families),
                  ["absolute_path", "credential", "email", "ipv4", "long_hex",
                   "url", "windows_path"],
                  "the scrub's families changed. R11 touches none of them; a "
                  "family that vanished would be a narrowing by deletion rather "
                  "than by threshold")


def trial_the_finding_is_the_projects_own_published_number_and_not_a_secret():
    """The whole reason the stop is a *decision* and not an incident.

    The match is `v1`'s manifest checksum. It is printed in the manifest, in the
    corpus README and in the public scorecard, so nothing is being disclosed by
    the corpus that this repository does not publish about itself. What it still
    is, is a 64-character hex run inside prose a corpus would carry, which is the
    one thing `SCRUB_PATTERNS`'s `long_hex` family exists to refuse — and the
    refusal is a human's to lift, not a session's.
    """
    with open(os.path.join(real_sessions.version_dir("v1"), "README.md"),
              "r", encoding="utf-8") as fh:
        readme = fh.read()
    require(FINDING_MATCH in readme,
            "v1's README no longer carries the checksum the scrub matches, so "
            "the claim that the finding is a published number of this project's "
            "own is no longer checkable here")
    require_equal(real_sessions.sha256("v1"), FINDING_MATCH,
                  "v1's frozen bytes no longer hash to the string the scrub "
                  "found — one of the two moved and neither may")


def trial_the_lapsed_line_is_under_the_policy_beside_its_two_siblings():
    """The lapse, repaired — and the sibling arithmetic that made eight the number.

    What stood here required the decision at store `t = 25` to shorten **two** of
    the three checksums it names and to write the third in full, because that is
    what made the finding *one line where a habit lapsed* rather than a habit the
    corpus family would have to change. `R11` clause 1 brought the third under
    the same decision, so the assertion advances by one: **all three** are now at
    or under the policy's eight characters, in the same sentence, at the same
    `t`, under the same event.

    Eight is not a number the ruling invented — it is the length `be595ec1`
    already used, in that sentence, for the same kind of object, written by the
    same session. This trial is where that stops being a claim.

    The event itself is unmoved and still fuel by construction: `t = 25`, the
    same `[L4] [PACKAGE]` summary, and `build_payload(summary_of_payload(p)) == p`
    — the property the whole transfer tier rests on and the one the refused
    shortcut would have broken. What changed is a length, and the trial says so
    by checking everything else did not.
    """
    from shell.dogfood import event

    payloads = _store_payloads()
    carriers = [(t, p) for t, p in enumerate(payloads)
                if p.get("log_line", "").startswith(FINDING_MOVE)]
    require_equal(len(carriers), 1,
                  "the store carries %d %s summaries; the record names one"
                  % (len(carriers), FINDING_MOVE))
    t, payload = carriers[0]
    require(payload.get("kind") == "session_summary",
            "the event carrying the lapse is no longer a session_summary")
    require_equal(event.build_payload(event.summary_of_payload(payload)), payload,
                  "the repaired event is no longer fuel by construction. R11 "
                  "clause 1 brings the store under a policy and the corpus is "
                  "then cut FROM the store — the moment a payload stops being "
                  "what build_payload produces, a v2 would be a conversion and "
                  "not a copy, which is the property the refused shortcut would "
                  "have broken")

    decisions = [d for d in payload.get("decisions", [])
                 if all(c in d for c in DECISION_CHECKSUMS)]
    require_equal(len(decisions), 1,
                  "the decision naming all three checksums (%s) is no longer a "
                  "single decision of the %s summary"
                  % (", ".join(DECISION_CHECKSUMS), FINDING_MOVE))
    runs = re.findall(r"\b[0-9a-f]{7,}\b", decisions[0])
    require_equal(sorted(runs), sorted(DECISION_CHECKSUMS),
                  "the decision's hex runs are %s; R11 clause 1 leaves exactly "
                  "the three the record names, all under the policy" % (runs,))
    for run in runs:
        require(len(run) <= POLICY_HEX_CHARS,
                "the decision carries %r at %d characters. R11 clause 1's policy "
                "is EIGHT, and the lapsed line was brought under the same "
                "decision that already governed its two siblings — a run above "
                "the policy here is that remedy taken back"
                % (run, len(run)))

    require("store t = %d" % (t,) in _record_text(),
            "V2-FREEZE-STOPPED.md does not name `store t = %d`, the event the "
            "finding was actually at" % (t,))


# ---- 2. nothing was frozen -------------------------------------------------

def trial_the_v2_freeze_ran_under_r11_and_the_record_says_why():
    """The one assertion this file reserved for the session that cut a `v2`.

    Until 2026-08-11 this required `VERSIONS == ("v1",)` and one registry entry,
    because `R11` clause 6 **unblocked** the freeze and expressly did not execute
    it. The cut has now happened under that authority, so the assertion turns
    over: two declared versions, two registry entries, two directories — and
    **`v1` exactly as it was**, which is the half that was never allowed to move
    and the half a freeze is most likely to break.

    The record is still required to exist and still required to say why the
    freeze was late. A stop that vanished the moment it was lifted would leave
    the ruling's evidence unauditable, which is the same reason
    `trial_the_historical_finding_is_still_recorded_where_it_happened` keeps the
    finding at full length in a document while the store no longer carries it.
    """
    require_equal(real_sessions.VERSIONS, ("v1", "v2"),
                  "corpora/real_sessions.py declares %r. R11 clause 6 authorized "
                  "exactly one cut — a v2 frozen from the store as the final "
                  "PACKAGE found it — and a version beyond that is a freeze no "
                  "entry in BOUNDARY-RULINGS.md unblocked"
                  % (real_sessions.VERSIONS,))
    require_equal(len(registry.REAL), 2,
                  "corpora/registry.py::REAL holds %d entries for two frozen "
                  "versions — REAL is derived from real_entries(), so a "
                  "disagreement here means a version was declared without being "
                  "registered and the §8.8 checksum law would skip it"
                  % (len(registry.REAL),))
    names = sorted(n for n in os.listdir(real_sessions.CORPUS_ROOT)
                   if os.path.isdir(os.path.join(real_sessions.CORPUS_ROOT, n)))
    require_equal(names, ["v1", "v2"],
                  "a version directory exists that VERSIONS does not declare: %s"
                  % (names,))
    require_equal(real_sessions.manifest("v1")["sha256"], FINDING_MATCH,
                  "v1's manifest checksum moved while a v2 was being frozen. "
                  "§9.2 makes v1 immutable forever and R11 clause 6 says so "
                  "again in its own text; refinements re-freeze, they never "
                  "re-write")
    require_equal(real_sessions.manifest("v1")["events"], 25,
                  "v1 no longer carries the 25 events every published v1 "
                  "transfer number was measured on")
    require(os.path.exists(RECORD),
            "V2-FREEZE-STOPPED.md is missing — a freeze that stopped and left no "
            "record is indistinguishable from one nobody attempted, and R11 "
            "clause 4 makes this document the precedent for every freeze this "
            "project runs")
    flat = _flat(_record_text())
    require("THE FREEZE HAS RUN" in flat,
            "V2-FREEZE-STOPPED.md carries no dated note recording that the cut "
            "it was blocking has happened, so a reader of the record cannot "
            "tell a live blocker from a lifted one")


def trial_the_second_declared_kind_is_fuel_by_construction():
    """`v2`'s `intend` payloads, checked by the grammar that produced them.

    `t_real_sessions.py::trial_the_corpus_is_fuel_by_construction_not_by_conversion`
    checks the `session_summary` grammar and is right to: it is the only kind
    `v1` carries. `v2` is the first REAL corpus in the project with a **second**
    declared kind, and an unchecked kind is exactly where a corpus stops being a
    copy without anybody noticing.

    The check is the grammar's own round trip, not a schema guess: an intention
    rebuilt from its three declared fields must come back byte-equal, and it must
    still **arm** — a payload that rebuilt but no longer armed would be a
    canonical value that is no longer an intention, which is the failure `§5 L5`
    is about.
    """
    from core.layers import l5_prospection as l5
    from shell.dogfood import event as ev

    seen = 0
    for version in real_sessions.VERSIONS:
        for i, p in enumerate(real_sessions.payloads(version)):
            kind = p.get("kind")
            require(kind in (ev.KIND, "intend"),
                    "%s[%d]: undeclared kind %r — every kind a REAL corpus "
                    "carries must have a grammar that can rebuild it, or the "
                    "fuel-by-construction claim covers only part of the file"
                    % (version, i, kind))
            if kind != "intend":
                continue
            seen += 1
            require_equal(l5.rebuild_intention(p["iid"], p["cond"], p["fire"]), p,
                          "%s[%d]: the intend payload is NOT the canonical "
                          "rebuild of its own three declared fields — this "
                          "corpus is a conversion of the store's promises and "
                          "not a snapshot of them" % (version, i))
            require(l5.arms(p) is not None,
                    "%s[%d]: the payload rebuilds and no longer ARMS. A frozen "
                    "intention that cannot arm is a canonical value wearing an "
                    "intention's fields" % (version, i))
    require_equal(seen, 4,
                  "the REAL family carries %d intend payloads; v2 was frozen "
                  "with 4 and v1 carries none" % (seen,))


def trial_the_record_states_the_three_refusals_a_session_could_have_taken():
    """The claims ledger discipline, applied to a decision record.

    A stop is worth nothing if the next session cannot see which shortcuts were
    available and declined. These three are the ones that existed.
    """
    flat = " ".join(_record_text().split())
    for fragment in ("freeze anyway", "the scrub reports; it never edits",
                     "fix or withdraw, never relax"):
        require(fragment in flat,
                "V2-FREEZE-STOPPED.md no longer records the refusal %r" % (fragment,))
    require("§9.2" in flat,
            "the record no longer names the clause that makes freezing "
            "irreversible")

    # 2026-08-10 — and R11 clause 3 carries all three into the ruling's own text.
    # The record states them; the entry HOLDS them. An entry that pointed at this
    # document instead of restating them would leave the road not taken outside
    # the thing that was ruled.
    ruling = _flat(_rulings_text())
    for fragment in ("freeze anyway", "the scrub reports; it never edits",
                     "fix or withdraw, never relax"):
        require(fragment in ruling,
                "BOUNDARY-RULINGS.md no longer carries the refusal %r. R11 "
                "clause 3 keeps all three shortcuts refused IN the entry"
                % (fragment,))


def trial_r11_carries_the_evidence_verbatim_in_both_directions():
    """Carriage by construction — the ruling and its record cannot drift apart.

    `R11` was drafted and appended in one session on the `R1`–`R3` precedent,
    which means the human's review of the evidence happens at the same PR as the
    ruling that rests on it. That makes one property load-bearing in a way it was
    not for `R4` through `R10`, each of which was appended from a draft reviewed
    an arc earlier: **the entry must quote the record, not summarize it.**

    So every fragment in `CARRIED` is required to occur in **both** documents —
    `V2-FREEZE-STOPPED.md` and `R11` — and the check runs in both directions on
    every suite run. A later session that reworded the record would break it; a
    later session that softened the quotation inside the ruling would break it;
    and neither can happen quietly. Compared on whitespace-normalized text with
    blockquote markers stripped, because markdown wraps.
    """
    record = _flat(_record_text())
    entry = _flat(_rulings_text())
    for fragment in CARRIED:
        needle = _flat(fragment)
        require(needle in record,
                "V2-FREEZE-STOPPED.md no longer carries %r… — R11 quotes it, so "
                "the two documents have drifted and the ruling's evidence is now "
                "a paraphrase of something that no longer says it"
                % (needle[:70],))
        require(needle in entry,
                "BOUNDARY-RULINGS.md no longer carries %r… — R11 carries the "
                "record's findings VERBATIM rather than restating them, which is "
                "what lets a reader of the entry skip the record without taking "
                "a later session's word for it" % (needle[:70],))


# ---- 3. the seam a decision would have to handle ---------------------------

def trial_the_survey_reads_the_pinned_v1_and_the_delta_is_arithmetic():
    """§3 of the record, asserted rather than described — and `R11` clause 2 applied.

    `trials/_l7tasks.py::_substrate_rows` is Stage-A code frozen at
    `[L6] [RULING]` and it read the REAL corpus through a late-bound `LATEST`.
    While `VERSIONS == ("v1",)` that is exactly `v1`, and the frozen Layer-7
    trial's `85 954` describes the 25 events it has always described. The moment
    a `v2` lands, the surveyed population becomes `85 954 − 25 + |v2|` and the
    frozen assertion goes red **for a reason that is not its own finding**.

    `R11` clause 2 rules **PIN** and the call site now names `"v1"` explicitly.
    **The value did not move, which is why this trial reads the SHAPE.** Today
    `LATEST` *is* `"v1"`, so the pinned call and the late-bound one return the
    same list — precisely the coincidence that made the seam invisible when the
    fixture was written, and precisely why a check on the total alone would not
    notice the default coming back. The `ast` read below is the one that bites
    in the session that writes the regression rather than in the session that
    freezes a `v2` two moves later.

    Everything the trial asserted before is still asserted: the survey carries
    one REAL row, it is labelled `real-sessions/v1`, it carries `v1`'s payloads,
    the total is 85 954, and the delta a freeze would cause is stated as a
    **formula** rather than a number — because the store grows every session and
    the seam does not.
    """
    with open(PINNED_SURVEY_FILE, "rb") as fh:
        tree = ast.parse(fh.read(), filename=PINNED_SURVEY_FILE)
    calls = [node for node in ast.walk(tree)
             if isinstance(node, ast.Call)
             and isinstance(node.func, ast.Attribute)
             and node.func.attr == "payloads"
             and isinstance(node.func.value, ast.Name)
             and node.func.value.id == "real_sessions"]
    require_equal(len(calls), 1,
                  "trials/_l7tasks.py makes %d real_sessions.payloads() calls; "
                  "R11 clause 2 pins the one the REAL row reads and a second "
                  "would be an unpinned path to the same seam" % (len(calls),))
    args = calls[0].args
    require(len(args) == 1 and isinstance(args[0], ast.Constant)
            and args[0].value == PINNED_VERSION,
            "trials/_l7tasks.py's REAL row no longer reads "
            "real_sessions.payloads(%r) — it reads the late-bound LATEST default "
            "that R11 clause 2 replaced. The surveyed total has NOT moved and "
            "will not until a v2 is frozen, which is the whole reason this check "
            "reads the shape: 85 954 must describe the same 25 events BY LAW AND "
            "NOT BY LUCK" % (PINNED_VERSION,))

    survey = _l7tasks.substrate_survey()
    real_rows = [row for row in survey if row["artifact"].startswith("real-sessions")]
    require_equal(len(real_rows), 1, "the survey carries %d REAL rows" % (len(real_rows),))
    row = real_rows[0]
    require_equal(row["artifact"], "real-sessions/v1",
                  "the survey's REAL row is labelled %r" % (row["artifact"],))
    require_equal(row["answerable"], len(real_sessions.payloads("v1")),
                  "the survey's REAL row no longer carries v1's payloads — the "
                  "late-bound default has already moved and the frozen trial is "
                  "measuring an artifact its own row does not name")
    require_equal(sum(r["answerable"] for r in survey), SURVEYED_ANSWERABLE,
                  "the surveyed answerable population moved; R8 clause 1 records "
                  "it and ascension/l7 asserts it")

    # 2026-08-11 — the pin now holds something back, which it never did before.
    # Until `v2` was frozen, `LATEST` *was* "v1" and the two readings returned
    # the same list; the clause could only be checked as a SHAPE. It can now be
    # checked as a DIFFERENCE, which is the stronger statement and the one R11
    # clause 2 actually makes.
    require(real_sessions.LATEST != PINNED_VERSION,
            "LATEST is still %r, so the pinned and late-bound readings still "
            "coincide and this trial is back to checking only a shape. That is "
            "not a failure of the pin — it means the REAL family stopped "
            "carrying the second version the freeze added" % (PINNED_VERSION,))
    late_bound = len(real_sessions.payloads(real_sessions.LATEST))
    would_be = SURVEYED_ANSWERABLE - row["answerable"] + late_bound
    require(would_be != SURVEYED_ANSWERABLE,
            "the late-bound reading would survey the same population as the "
            "pinned one, so §3 of the record describes nothing and clause 2 "
            "pinned a binding that could not move")
    require_equal(sum(r["answerable"] for r in survey), SURVEYED_ANSWERABLE,
                  "the surveyed population moved WITH a v2 frozen — which is "
                  "precisely the red R11 clause 2 exists to prevent, and it "
                  "would be a red for a reason that is not the frozen trial's "
                  "own finding (the property is unchanged: the same instrument "
                  "reads absent = 0 on the store v2 was cut from)")
    require("85 979" in _record_text() or "85979" in _record_text(),
            "V2-FREEZE-STOPPED.md no longer records the figure the seam was "
            "measured at")


def trial_the_live_store_falls_inside_the_refused_class_by_the_same_instrument():
    """The property the seam does NOT threaten, measured so it cannot be assumed.

    `R8` clause 1's kill is that no frozen artifact carries a query whose answer
    is absent from its own stream. Read the live store through the survey's own
    fold and `absent = 0`: a `v2` would join the refused class and force no
    composition. So what a freeze would move is the POPULATION and never the
    FINDING — which is precisely why the red it would cause is the wrong red.

    Deliberately NOT written into `laws/t_rulings.py::REFUSED_STOCK`: extending a
    ruling's holding to an artifact a human never ruled on is a ruling's business
    and not a session's, and this measurement is the evidence such a ruling would
    be taken on.

    > **Dated note, 2026-08-11 (`[L9] [PACKAGE]`) — the restraint now has teeth,
    > because the artifact exists.** Until today `v2` was not in `REFUSED_STOCK`
    > for the trivial reason that there was no `v2`; a ruling *"extends its
    > holding to an artifact that EXISTS"* (`R11` clause 2), and none did. Now one
    > does exist, the omission is a choice a session could reverse in one line,
    > and `R11` clause 6(3) forbids exactly that: the session that cuts `v2` **may
    > not** add it to `R8` clause 1's stock, nor move 85 954. Both prohibitions
    > are asserted below rather than trusted to this docstring.
    """
    payloads = _store_payloads()
    answerable, absent = _l7tasks._answer_values_in_stream(payloads, list(payloads))
    require_equal(answerable, len(payloads),
                  "the survey's own fold does not read every store event as an "
                  "answerable query")
    require_equal(absent, 0,
                  "the live store carries %d answer(s) absent from its own "
                  "stream — it would NOT join R8 clause 1's refused class, and "
                  "V2-FREEZE-STOPPED.md §3 says the opposite" % (absent,))

    rulings = _rulings_module()
    stock = tuple(rulings.REFUSED_STOCK)
    require("real-sessions/v2" not in stock,
            "corpora/real-sessions/v2 has been added to R8 clause 1's "
            "REFUSED_STOCK. R11 clause 6(3) expressly forbids the session that "
            "cuts v2 from doing so: R8's kill was taken on a stock a human ruled "
            "on, and extending it to an artifact that did not exist when the "
            "ruling was written is a ruling's business and not a session's. The "
            "measurement above is the evidence such a ruling would be taken on, "
            "and it is not the ruling")
    require("real-sessions/v1" in stock,
            "corpora/real-sessions/v1 has LEFT R8 clause 1's REFUSED_STOCK — the "
            "fifth substrate kill names it, and freezing a successor does not "
            "retire the artifact a ruling was taken on")
