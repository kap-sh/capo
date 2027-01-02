"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAggregateRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_aggregate_request

InventoryAggregateRequestList: TypeAlias = list[
    "capo_acm.types.inventory_aggregate_request.InventoryAggregateRequest"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryAggregateRequestList) -> list:
    import capo_acm.types.inventory_aggregate_request

    out: list = []
    for item in value:
        out.append(
            capo_acm.types.inventory_aggregate_request._serialize_aws_json_1_1(item)
        )
    return out
