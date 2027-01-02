"""Generated from Smithy shape ``com.amazonaws.connect#PrimaryValuesResponseSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.primary_value_response

PrimaryValuesResponseSet: TypeAlias = list[
    "capo_connect.types.primary_value_response.PrimaryValueResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrimaryValuesResponseSet:
    import capo_connect.types.primary_value_response

    out: PrimaryValuesResponseSet = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.primary_value_response._deserialize_json(item))
    return out
