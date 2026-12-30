"""Generated from Smithy shape ``com.amazonaws.quicksight#Ingestions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.ingestion

Ingestions: TypeAlias = list["capo_quicksight.types.ingestion.Ingestion"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Ingestions:
    import capo_quicksight.types.ingestion

    out: Ingestions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.ingestion.deserialize_json(item))
    return out
