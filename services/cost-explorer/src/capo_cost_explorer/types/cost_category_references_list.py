"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostCategoryReferencesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_category_reference

CostCategoryReferencesList: TypeAlias = list[
    "capo_cost_explorer.types.cost_category_reference.CostCategoryReference"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CostCategoryReferencesList:
    import capo_cost_explorer.types.cost_category_reference

    out: CostCategoryReferencesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.cost_category_reference._deserialize_aws_json_1_1(
                item
            )
        )
    return out
