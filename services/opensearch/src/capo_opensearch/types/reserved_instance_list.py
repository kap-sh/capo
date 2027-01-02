"""Generated from Smithy shape ``com.amazonaws.opensearch#ReservedInstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.reserved_instance

ReservedInstanceList: TypeAlias = list[
    "capo_opensearch.types.reserved_instance.ReservedInstance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReservedInstanceList:
    import capo_opensearch.types.reserved_instance

    out: ReservedInstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.reserved_instance._deserialize_json(item))
    return out
