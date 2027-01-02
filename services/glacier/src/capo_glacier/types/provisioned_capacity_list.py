"""Generated from Smithy shape ``com.amazonaws.glacier#ProvisionedCapacityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glacier.types.provisioned_capacity_description

ProvisionedCapacityList: TypeAlias = list[
    "capo_glacier.types.provisioned_capacity_description.ProvisionedCapacityDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProvisionedCapacityList:
    import capo_glacier.types.provisioned_capacity_description

    out: ProvisionedCapacityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glacier.types.provisioned_capacity_description._deserialize_json(item)
        )
    return out
