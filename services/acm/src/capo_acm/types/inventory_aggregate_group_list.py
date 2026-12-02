"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAggregateGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_aggregate_group

InventoryAggregateGroupList: TypeAlias = list[
    "capo_acm.types.inventory_aggregate_group.InventoryAggregateGroup"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryAggregateGroupList) -> list:
    import capo_acm.types.inventory_aggregate_group

    out: list = []
    for item in value:
        out.append(
            capo_acm.types.inventory_aggregate_group.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> InventoryAggregateGroupList:
    import capo_acm.types.inventory_aggregate_group

    out: InventoryAggregateGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm.types.inventory_aggregate_group.deserialize_aws_json_1_1(item)
        )
    return out
