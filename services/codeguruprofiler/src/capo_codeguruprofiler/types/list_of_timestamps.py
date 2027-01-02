"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#ListOfTimestamps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.timestamp_structure

ListOfTimestamps: TypeAlias = list[
    "capo_codeguruprofiler.types.timestamp_structure.TimestampStructure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfTimestamps:
    import capo_codeguruprofiler.types.timestamp_structure

    out: ListOfTimestamps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguruprofiler.types.timestamp_structure._deserialize_json(item)
        )
    return out
