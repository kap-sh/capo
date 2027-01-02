"""Generated from Smithy shape ``com.amazonaws.billingconductor#GetBillingGroupCostReportOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_group_cost_report_results_list
    import capo_billingconductor.types.token


class GetBillingGroupCostReportOutput(TypedDict, closed=True):
    billing_group_cost_report_results: NotRequired[
        "capo_billingconductor.types.billing_group_cost_report_results_list.BillingGroupCostReportResultsList"
    ]
    """<p>The list of margin summary reports.</p>"""
    next_token: NotRequired["capo_billingconductor.types.token.Token"]
    """<p>The pagination token used on subsequent calls to get reports.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBillingGroupCostReportOutput:
    out: GetBillingGroupCostReportOutput = {}  # type: ignore[typeddict-item]
    if data.get("BillingGroupCostReportResults") is not None:
        import capo_billingconductor.types.billing_group_cost_report_results_list

        out["billing_group_cost_report_results"] = (
            capo_billingconductor.types.billing_group_cost_report_results_list._deserialize_json(
                data["BillingGroupCostReportResults"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
