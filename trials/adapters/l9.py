"""trials/adapters/l9.py — the Layer-9 adapter (INTERFACE.md). The last one.

Presents `core.layers.l9_birth` as the generic interface the trial harness speaks
(`empty` / `make_engine` / `ingest` / `query` / `snapshot` / `restore` /
`last_cost`), plus the declared emission reading and the birth ledger's own
accessors for the ops and strain trials to assert against directly. Trials import
this adapter, never the engine internals.

The layers below are untouched: `adapters/l1.py` still binds `core.engine`,
`adapters/l2.py` `core.layers.l2_recall`, … and `adapters/l8.py`
`core.layers.l8_self_description`, so `anchors/l1.json` … `anchors/l8.json`
replay through their own engines and stay byte-identical forever (`§9`). This
adapter binds the additive Layer-9 engine, whose `make_engine(8)` **is** the
frozen Layer-8 state and verbs — the humility counterpart to the full
`layer_cap = 9` emitting engine (`§7.4`), and the one edge
`humility/l9::trial_the_layer9_engine_capped_to_eight_is_identically_incapable`
exists to catch: the `emit` op must not leak through the cap.

The adapter carries the **implicit half** of the `§7` contract that
`trials/adapters/README.md` records — `state.occupancy`, `state.budget_cap` and
`state.next_t` read as plain attributes, `restore(bytes) -> state` beside the
three declared operations, an **integer permille** confidence on every Answer
from Layer 6, Layer 7's `lineage` on a `generate` Answer, and Layer 8's paired
tag-and-lineage on a self-descriptive one. Layer 9 adds ONE requirement to that
list and it is a consequence of `R10` clauses 4 and 6(a) rather than a new field:
an **emission Answer carries three things** — a `value` that is the PAIR
(`spec`, `codec`), a `§4.2` tag under reading (B) (`kind == "aggregate"`), and
`lineage == "generated"`. The three claims are orthogonal — one is the machine,
one says how the answer reached the caller, one says what the item is — and an
Answer carrying only some of them is a contract violation and not a low score.

**And the ledger's own diagnostic, `{"op": "birth"}`, is UNTAGGED**, which is a
restraint rather than an oversight and is recorded here because the adapter is
where a reader looks for the contract. `R10` clause 6(a) takes reading (B) for
`§4.2` **on an emission** and for nothing else, so tagging a ledger answer would
be taking a reading no ruling gave it. Layer 7's `lineage` op — the ledger
diagnostic over exactly this kind of fact, which events carry composed content —
is untagged, and Layer 8's `description` is tagged only because `§5 L8` makes the
state itself that layer's subject. Layer 9's subject is the SUCCESSOR, so its
ledger diagnostic joins `README-l7 §5`'s inherited untagged class, and
`ops/l9/t_l9_emission.py` pins that class at cap 9 in both directions.
"""

from core.layers.l9_birth import (
    # generic interface (§7)
    empty, make_engine, ingest, query, snapshot, restore,
    last_cost, state_checksum, DEFAULT_BUDGET,
    # raw verbs (§5 L1 + L2/L3 recall + L4 consolidation + L5 prospection)
    write, read, read_range, recall, retained, new_state,
    current, asof, profile, covers_from,
    fired_by, pending_iids, fired_iids,
    # the declared emission reading — the ONE reading this layer adds
    L9State, EMIT_OP, BIRTH_OP, SPEC_KIND, SPEC_FIELDS, SPEC_FIELD_TYPES,
    BIRTH_FORM, BIRTH_ENTRY_CELLS,
    emits_successor, specification, codec_for,
    # the birth ledger — the one field this layer adds
    born_cells, birth_of, born_held,
    # pricing
    accounted_occupancy, described_cells, pending_cells, fired_cells,
    chain_cells, irreducible_cells, rows_cells, index_cells, lineage_cells,
    # constants & snapshot integrity
    CorruptSnapshot, MAGIC, LAYER,
)

# The Layer-8 surface the inherited batteries and the older strain trials speak,
# re-exported unchanged so one adapter answers for the whole ladder.
from core.layers.l8_self_description import (
    L8State, CENSUS_OP, DESCRIPTION_OP, CENSUS_SUBJECTS, REACH_SUBJECTS,
    LOSS_SUBJECTS, PREDICATED_SUBJECTS, DESCRIPTION_FORM, DESCRIPTION_KIND,
    DESCRIPTION_FIELDS, DESCRIPTION_ENTRY_CELLS,
    describes_state, census, census_support,
    reachable, chain_lengths, weight_alphabet,
    compositions, bounds_lost_weight,
    description_of, described_held,
)
from core.layers.l7_generation import (
    L7State, COMPOSITION_FORM, PROFILE_FORM, PART_KIND, PROFILE_KIND,
    COMPOUND_CLASS, HUE_KEY, MASS_KEY, HUES, GRADES,
    compose, profile_form_ok, parts_of, profiles_of, is_compound, latest,
    material, profile_of, composed_only, generate,
    OBSERVED, GENERATED, LINEAGE_VOCAB, LINEAGE_ENTRY_CELLS,
    own_generation, lineage_rung, lineage_of,
)
from core.layers.l6_meta_memory import (
    L6State, SET_ONCE_KEYS, permille, confidence_for, claimants,
    visible_chain, n_distinct, set_once, ties, CERTAIN, NO_ANSWER,
)
from core.layers.l5_prospection import (
    L5State, intention, rebuild_intention, arms, readable, satisfies,
    INTENTION_KIND, INTENTION_FORM, PREDICATES, CONNECTIVES,
)
from core.layers.l4_consolidation import (
    L4State, facet, rebuild, invertible, atlas_after,
    row_shape, row_values, row_payload, ASSERTION_FORMS,
)
from core.layers.l3_forgetting import grammar_weight

__all__ = [
    "empty", "make_engine", "ingest", "query", "snapshot", "restore",
    "last_cost", "state_checksum", "DEFAULT_BUDGET",
    "write", "read", "read_range", "recall", "retained", "new_state",
    "current", "asof", "profile", "covers_from",
    "fired_by", "pending_iids", "fired_iids",
    "L9State", "EMIT_OP", "BIRTH_OP", "SPEC_KIND", "SPEC_FIELDS",
    "SPEC_FIELD_TYPES",
    "BIRTH_FORM", "BIRTH_ENTRY_CELLS",
    "emits_successor", "specification", "codec_for",
    "born_cells", "birth_of", "born_held",
    "accounted_occupancy", "described_cells", "pending_cells", "fired_cells",
    "chain_cells", "irreducible_cells", "rows_cells", "index_cells",
    "lineage_cells",
    "CorruptSnapshot", "MAGIC", "LAYER",
    "L8State", "CENSUS_OP", "DESCRIPTION_OP", "CENSUS_SUBJECTS",
    "REACH_SUBJECTS", "LOSS_SUBJECTS", "PREDICATED_SUBJECTS",
    "DESCRIPTION_FORM", "DESCRIPTION_KIND", "DESCRIPTION_FIELDS",
    "DESCRIPTION_ENTRY_CELLS", "describes_state", "census", "census_support",
    "reachable", "chain_lengths", "weight_alphabet",
    "compositions", "bounds_lost_weight",
    "description_of", "described_held",
    "L7State", "COMPOSITION_FORM", "PROFILE_FORM", "PART_KIND", "PROFILE_KIND",
    "COMPOUND_CLASS", "HUE_KEY", "MASS_KEY", "HUES", "GRADES",
    "compose", "profile_form_ok", "parts_of", "profiles_of", "is_compound",
    "latest", "material", "profile_of", "composed_only", "generate",
    "OBSERVED", "GENERATED", "LINEAGE_VOCAB", "LINEAGE_ENTRY_CELLS",
    "own_generation", "lineage_rung", "lineage_of",
    "L6State", "SET_ONCE_KEYS", "permille", "confidence_for", "claimants",
    "visible_chain", "n_distinct", "set_once", "ties", "CERTAIN", "NO_ANSWER",
    "L5State", "intention", "rebuild_intention", "arms", "readable",
    "satisfies", "INTENTION_KIND", "INTENTION_FORM", "PREDICATES",
    "CONNECTIVES",
    "L4State", "facet", "rebuild", "invertible", "atlas_after",
    "row_shape", "row_values", "row_payload", "ASSERTION_FORMS",
    "grammar_weight",
]
