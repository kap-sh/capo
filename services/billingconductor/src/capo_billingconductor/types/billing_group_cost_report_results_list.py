"""Generated from Smithy shape ``com.amazonaws.billingconductor#BillingGroupCostReportResultsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_group_cost_report_result_element

BillingGroupCostReportResultsList: TypeAlias = list[
    "capo_billingconductor.types.billing_group_cost_report_result_element.BillingGroupCostReportResultElement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BillingGroupCostReportResultsList:
    import capo_billingconductor.types.billing_group_cost_report_result_element

    out: BillingGroupCostReportResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billingconductor.types.billing_group_cost_report_result_element._deserialize_json(
                item
            )
        )
    return out
