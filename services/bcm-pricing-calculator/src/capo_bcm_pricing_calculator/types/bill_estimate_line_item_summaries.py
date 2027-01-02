"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BillEstimateLineItemSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_estimate_line_item_summary

BillEstimateLineItemSummaries: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.bill_estimate_line_item_summary.BillEstimateLineItemSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BillEstimateLineItemSummaries:
    import capo_bcm_pricing_calculator.types.bill_estimate_line_item_summary

    out: BillEstimateLineItemSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.bill_estimate_line_item_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
