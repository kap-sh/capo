"""Generated from Smithy shape ``com.amazonaws.costexplorer#UpdateCostAllocationTagsStatusErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.update_cost_allocation_tags_status_error

UpdateCostAllocationTagsStatusErrors: TypeAlias = list[
    "capo_cost_explorer.types.update_cost_allocation_tags_status_error.UpdateCostAllocationTagsStatusError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UpdateCostAllocationTagsStatusErrors:
    import capo_cost_explorer.types.update_cost_allocation_tags_status_error

    out: UpdateCostAllocationTagsStatusErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.update_cost_allocation_tags_status_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
