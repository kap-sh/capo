"""Generated from Smithy shape ``com.amazonaws.wellarchitected#PillarNotes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.notes
    import capo_wellarchitected.types.pillar_id

PillarNotes: TypeAlias = dict[
    "capo_wellarchitected.types.pillar_id.PillarId",
    "capo_wellarchitected.types.notes.Notes",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: PillarNotes) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
