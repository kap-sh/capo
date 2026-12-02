"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#GetUsageLinesEstimatedCostLineItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item

GetUsageLinesEstimatedCostLineItemList: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item.GetUsageLinesEstimatedCostLineItem"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetUsageLinesEstimatedCostLineItemList) -> list:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item

    out: list = []
    for item in value:
        out.append(
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> GetUsageLinesEstimatedCostLineItemList:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item

    out: GetUsageLinesEstimatedCostLineItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item.deserialize_aws_json_1_0(
                item
            )
        )
    return out
