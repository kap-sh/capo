"""Generated from Smithy shape ``com.amazonaws.costexplorer#DescribeCostCategoryDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_category


class DescribeCostCategoryDefinitionResponse(TypedDict, closed=True):
    cost_category: NotRequired["capo_cost_explorer.types.cost_category.CostCategory"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCostCategoryDefinitionResponse:
    out: DescribeCostCategoryDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("CostCategory") is not None:
        import capo_cost_explorer.types.cost_category

        out["cost_category"] = (
            capo_cost_explorer.types.cost_category._deserialize_aws_json_1_1(
                data["CostCategory"]
            )
        )
    return out
