"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostAllocationTagBackfillRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_allocation_tag_backfill_request

CostAllocationTagBackfillRequestList: TypeAlias = list[
    "capo_cost_explorer.types.cost_allocation_tag_backfill_request.CostAllocationTagBackfillRequest"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CostAllocationTagBackfillRequestList:
    import capo_cost_explorer.types.cost_allocation_tag_backfill_request

    out: CostAllocationTagBackfillRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.cost_allocation_tag_backfill_request._deserialize_aws_json_1_1(
                item
            )
        )
    return out
