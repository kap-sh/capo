"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillEstimateLineItemsFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.list_bill_estimate_line_items_filter

ListBillEstimateLineItemsFilters: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.list_bill_estimate_line_items_filter.ListBillEstimateLineItemsFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBillEstimateLineItemsFilters) -> list:
    import capo_bcm_pricing_calculator.types.list_bill_estimate_line_items_filter

    out: list = []
    for item in value:
        out.append(
            capo_bcm_pricing_calculator.types.list_bill_estimate_line_items_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
