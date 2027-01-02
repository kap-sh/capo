"""Generated from Smithy shape ``com.amazonaws.licensemanager#ResourceInventoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.resource_inventory

ResourceInventoryList: TypeAlias = list[
    "capo_license_manager.types.resource_inventory.ResourceInventory"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceInventoryList:
    import capo_license_manager.types.resource_inventory

    out: ResourceInventoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.resource_inventory._deserialize_aws_json_1_1(
                item
            )
        )
    return out
