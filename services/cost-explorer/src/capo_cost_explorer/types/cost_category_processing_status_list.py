"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostCategoryProcessingStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_category_processing_status

CostCategoryProcessingStatusList: TypeAlias = list[
    "capo_cost_explorer.types.cost_category_processing_status.CostCategoryProcessingStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CostCategoryProcessingStatusList:
    import capo_cost_explorer.types.cost_category_processing_status

    out: CostCategoryProcessingStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.cost_category_processing_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
