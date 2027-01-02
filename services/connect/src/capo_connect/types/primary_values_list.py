"""Generated from Smithy shape ``com.amazonaws.connect#PrimaryValuesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.record_primary_value

PrimaryValuesList: TypeAlias = list[
    "capo_connect.types.record_primary_value.RecordPrimaryValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrimaryValuesList:
    import capo_connect.types.record_primary_value

    out: PrimaryValuesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.record_primary_value._deserialize_json(item))
    return out
