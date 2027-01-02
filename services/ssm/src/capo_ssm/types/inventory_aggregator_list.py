"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryAggregatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.inventory_aggregator

InventoryAggregatorList: TypeAlias = list[
    "capo_ssm.types.inventory_aggregator.InventoryAggregator"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryAggregatorList) -> list:
    import capo_ssm.types.inventory_aggregator

    out: list = []
    for item in value:
        out.append(capo_ssm.types.inventory_aggregator._serialize_aws_json_1_1(item))
    return out
