"""trials/adapters/l8.py — the Layer-8 adapter (INTERFACE.md).

Presents `core.layers.l8_self_description` as the generic interface the trial
harness speaks (`empty` / `make_engine` / `ingest` / `query` / `snapshot` /
`restore` / `last_cost`), plus the declared census reading and the
self-description ledger's own accessors for the ops and strain trials to assert
against directly. Trials import this adapter, never the engine internals.

The layers below are untouched: `adapters/l1.py` still binds `core.engine`,
`adapters/l2.py` `core.layers.l2_recall`, … and `adapters/l7.py`
`core.layers.l7_generation`, so `anchors/l1.json` … `anchors/l7.json` replay
through their own engines and stay byte-identical forever (`§9`). This adapter
binds the additive Layer-8 engine, whose `make_engine(7)` **is** the frozen
Layer-7 state and verbs — the humility counterpart to the full `layer_cap = 8`
self-description engine (`§7.4`), and the one edge
`humility/l8::trial_the_layer8_engine_capped_to_seven_is_identically_incapable`
exists to catch: the census op must not leak through the cap.

The adapter carries the **implicit half** of the `§7` contract that
`trials/adapters/README.md` records — `state.occupancy`, `state.budget_cap` and
`state.next_t` read as plain attributes, `restore(bytes) -> state` beside the
three declared operations, an **integer permille** confidence on every Answer
from Layer 6, and Layer 7's `lineage` on a `generate` Answer. Layer 8 adds ONE
requirement to that list and it is a consequence of `R9` clauses 4 and 5 rather
than a new field: a **self-descriptive Answer carries both** a `§4.2` tag under
reading (B) (`kind == "aggregate"`, or `"absent"` on the ledger's own justified
negative) **and** `lineage == "generated"`. The two claims are orthogonal — one
says how the answer reached the caller, the other what the item is — and an
Answer carrying only one of them is a contract violation and not a low score.
"""

from core.layers.l8_self_description import (
    # generic interface (§7)
    empty, make_engine, ingest, query, snapshot, restore,
    last_cost, state_checksum, DEFAULT_BUDGET,
    # raw verbs (§5 L1 + L2/L3 recall + L4 consolidation + L5 prospection)
    write, read, read_range, recall, retained, new_state,
    current, asof, profile, covers_from,
    fired_by, pending_iids, fired_iids,
    # the declared census reading — the ONE reading this layer adds
    L8State, CENSUS_OP, DESCRIPTION_OP, CENSUS_SUBJECTS, REACH_SUBJECTS,
    LOSS_SUBJECTS, PREDICATED_SUBJECTS, DESCRIPTION_FORM, DESCRIPTION_KIND,
    DESCRIPTION_FIELDS, DESCRIPTION_ENTRY_CELLS,
    describes_state, census, census_support,
    reachable, chain_lengths, weight_alphabet,
    compositions, bounds_lost_weight,
    # the self-description ledger — the one field this layer adds
    described_cells, description_of, described_held,
    # pricing
    accounted_occupancy, pending_cells, fired_cells,
    chain_cells, irreducible_cells, rows_cells, index_cells,
    # constants & snapshot integrity
    CorruptSnapshot, MAGIC, LAYER,
)

# The Layer-7, Layer-6, Layer-5 and Layer-4 surfaces the inherited batteries and
# the older strain trials speak, re-exported unchanged so one adapter answers for
# the whole ladder.
from core.layers.l7_generation import (
    L7State, COMPOSITION_FORM, PROFILE_FORM, PART_KIND, PROFILE_KIND,
    COMPOUND_CLASS, HUE_KEY, MASS_KEY, HUES, GRADES,
    compose, profile_form_ok, parts_of, profiles_of, is_compound, latest,
    material, profile_of, composed_only, generate,
    OBSERVED, GENERATED, LINEAGE_VOCAB, LINEAGE_ENTRY_CELLS,
    own_generation, lineage_rung, lineage_of, lineage_cells,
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
    "L8State", "CENSUS_OP", "DESCRIPTION_OP", "CENSUS_SUBJECTS",
    "REACH_SUBJECTS", "LOSS_SUBJECTS", "PREDICATED_SUBJECTS",
    "DESCRIPTION_FORM", "DESCRIPTION_KIND", "DESCRIPTION_FIELDS",
    "DESCRIPTION_ENTRY_CELLS", "describes_state", "census", "census_support",
    "reachable", "chain_lengths", "weight_alphabet",
    "compositions", "bounds_lost_weight",
    "described_cells", "description_of", "described_held",
    "accounted_occupancy", "pending_cells", "fired_cells",
    "chain_cells", "irreducible_cells", "rows_cells", "index_cells",
    "CorruptSnapshot", "MAGIC", "LAYER",
    "L7State", "COMPOSITION_FORM", "PROFILE_FORM", "PART_KIND", "PROFILE_KIND",
    "COMPOUND_CLASS", "HUE_KEY", "MASS_KEY", "HUES", "GRADES",
    "compose", "profile_form_ok", "parts_of", "profiles_of", "is_compound",
    "latest", "material", "profile_of", "composed_only", "generate",
    "OBSERVED", "GENERATED", "LINEAGE_VOCAB", "LINEAGE_ENTRY_CELLS",
    "own_generation", "lineage_rung", "lineage_of", "lineage_cells",
    "L6State", "SET_ONCE_KEYS", "permille", "confidence_for", "claimants",
    "visible_chain", "n_distinct", "set_once", "ties", "CERTAIN", "NO_ANSWER",
    "L5State", "intention", "rebuild_intention", "arms", "readable",
    "satisfies", "INTENTION_KIND", "INTENTION_FORM", "PREDICATES",
    "CONNECTIVES",
    "L4State", "facet", "rebuild", "invertible", "atlas_after",
    "row_shape", "row_values", "row_payload", "ASSERTION_FORMS",
    "grammar_weight",
]
