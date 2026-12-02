"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAggregateResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_aggregate_result

InventoryAggregateResultList: TypeAlias = list[
    "capo_acm.types.inventory_aggregate_result.InventoryAggregateResult"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryAggregateResultList) -> list:
    import capo_acm.types.inventory_aggregate_result

    out: list = []
    for item in value:
        out.append(
            capo_acm.types.inventory_aggregate_result.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> InventoryAggregateResultList:
    import capo_acm.types.inventory_aggregate_result

    out: InventoryAggregateResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm.types.inventory_aggregate_result.deserialize_aws_json_1_1(item)
        )
    return out
