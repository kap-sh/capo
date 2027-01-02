"""Generated from Smithy shape ``com.amazonaws.opensearch#ReservedInstanceOfferingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.reserved_instance_offering

ReservedInstanceOfferingList: TypeAlias = list[
    "capo_opensearch.types.reserved_instance_offering.ReservedInstanceOffering"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReservedInstanceOfferingList:
    import capo_opensearch.types.reserved_instance_offering

    out: ReservedInstanceOfferingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearch.types.reserved_instance_offering._deserialize_json(item)
        )
    return out
