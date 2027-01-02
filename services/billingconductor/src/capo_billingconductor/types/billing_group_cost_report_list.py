"""Generated from Smithy shape ``com.amazonaws.billingconductor#BillingGroupCostReportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_group_cost_report_element

BillingGroupCostReportList: TypeAlias = list[
    "capo_billingconductor.types.billing_group_cost_report_element.BillingGroupCostReportElement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BillingGroupCostReportList:
    import capo_billingconductor.types.billing_group_cost_report_element

    out: BillingGroupCostReportList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billingconductor.types.billing_group_cost_report_element._deserialize_json(
                item
            )
        )
    return out
