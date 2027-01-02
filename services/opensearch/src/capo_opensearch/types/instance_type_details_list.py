"""Generated from Smithy shape ``com.amazonaws.opensearch#InstanceTypeDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.instance_type_details

InstanceTypeDetailsList: TypeAlias = list[
    "capo_opensearch.types.instance_type_details.InstanceTypeDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceTypeDetailsList:
    import capo_opensearch.types.instance_type_details

    out: InstanceTypeDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.instance_type_details._deserialize_json(item))
    return out
