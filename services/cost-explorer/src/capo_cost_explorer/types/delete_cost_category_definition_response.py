"""Generated from Smithy shape ``com.amazonaws.costexplorer#DeleteCostCategoryDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.arn
    import capo_cost_explorer.types.zoned_date_time


class DeleteCostCategoryDefinitionResponse(TypedDict, closed=True):
    cost_category_arn: NotRequired["capo_cost_explorer.types.arn.Arn"]
    """<p>The unique identifier for your cost category. </p>"""
    effective_end: NotRequired["capo_cost_explorer.types.zoned_date_time.ZonedDateTime"]
    """<p>The effective end date of the cost category after you delete it. The deleted cost category doesn't categorize costs after this date.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteCostCategoryDefinitionResponse) -> dict:
    out: dict = {}
    if "cost_category_arn" in value:
        out["CostCategoryArn"] = value["cost_category_arn"]
    if "effective_end" in value:
        out["EffectiveEnd"] = value["effective_end"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteCostCategoryDefinitionResponse:
    out: DeleteCostCategoryDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("CostCategoryArn") is not None:
        out["cost_category_arn"] = data["CostCategoryArn"]
    if data.get("EffectiveEnd") is not None:
        out["effective_end"] = data["EffectiveEnd"]
    return out
