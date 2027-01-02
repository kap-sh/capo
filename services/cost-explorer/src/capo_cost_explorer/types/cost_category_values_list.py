"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostCategoryValuesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_category_value

CostCategoryValuesList: TypeAlias = list[
    "capo_cost_explorer.types.cost_category_value.CostCategoryValue"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CostCategoryValuesList:
    return [item for item in data if item is not None]
