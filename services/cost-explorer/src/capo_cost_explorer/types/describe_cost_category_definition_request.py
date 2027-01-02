"""Generated from Smithy shape ``com.amazonaws.costexplorer#DescribeCostCategoryDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.arn
    import capo_cost_explorer.types.zoned_date_time


class DescribeCostCategoryDefinitionRequest(TypedDict, closed=True):
    cost_category_arn: "capo_cost_explorer.types.arn.Arn"
    """<p>The unique identifier for your cost category. </p>"""
    effective_on: NotRequired["capo_cost_explorer.types.zoned_date_time.ZonedDateTime"]
    """<p>The date when the cost category was effective. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeCostCategoryDefinitionRequest) -> dict:
    out: dict = {}
    out["CostCategoryArn"] = value["cost_category_arn"]
    if "effective_on" in value:
        out["EffectiveOn"] = value["effective_on"]
    return out
