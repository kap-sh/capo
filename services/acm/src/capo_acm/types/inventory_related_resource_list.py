"""Generated from Smithy shape ``com.amazonaws.acm#InventoryRelatedResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_related_resource

InventoryRelatedResourceList: TypeAlias = list[
    "capo_acm.types.inventory_related_resource.InventoryRelatedResource"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InventoryRelatedResourceList:
    import capo_acm.types.inventory_related_resource

    out: InventoryRelatedResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm.types.inventory_related_resource._deserialize_aws_json_1_1(item)
        )
    return out
