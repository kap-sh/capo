"""Generated from Smithy shape ``com.amazonaws.licensemanager#InventoryFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.inventory_filter

InventoryFilterList: TypeAlias = list[
    "capo_license_manager.types.inventory_filter.InventoryFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryFilterList) -> list:
    import capo_license_manager.types.inventory_filter

    out: list = []
    for item in value:
        out.append(
            capo_license_manager.types.inventory_filter._serialize_aws_json_1_1(item)
        )
    return out
