"""Generated from Smithy shape ``com.amazonaws.acm#InventoryRelatedResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_related_resource

InventoryRelatedResourceList: TypeAlias = list[
    "capo_acm.types.inventory_related_resource.InventoryRelatedResource"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryRelatedResourceList) -> list:
    import capo_acm.types.inventory_related_resource

    out: list = []
    for item in value:
        out.append(
            capo_acm.types.inventory_related_resource.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> InventoryRelatedResourceList:
    import capo_acm.types.inventory_related_resource

    out: InventoryRelatedResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm.types.inventory_related_resource.deserialize_aws_json_1_1(item)
        )
    return out
