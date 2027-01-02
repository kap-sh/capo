"""Generated from Smithy shape ``com.amazonaws.neptunedata#SubjectStructures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptunedata.types.subject_structure

SubjectStructures: TypeAlias = list[
    "capo_neptunedata.types.subject_structure.SubjectStructure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubjectStructures:
    import capo_neptunedata.types.subject_structure

    out: SubjectStructures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptunedata.types.subject_structure._deserialize_json(item))
    return out
