"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListBillingGroupCostReportsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_group_cost_report_list
    import capo_billingconductor.types.token


class ListBillingGroupCostReportsOutput(TypedDict, closed=True):
    billing_group_cost_reports: NotRequired[
        "capo_billingconductor.types.billing_group_cost_report_list.BillingGroupCostReportList"
    ]
    """<p>A list of <code>BillingGroupCostReportElement</code> retrieved. </p>"""
    next_token: NotRequired["capo_billingconductor.types.token.Token"]
    """<p>The pagination token that's used on subsequent calls to get reports. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBillingGroupCostReportsOutput:
    out: ListBillingGroupCostReportsOutput = {}  # type: ignore[typeddict-item]
    if data.get("BillingGroupCostReports") is not None:
        import capo_billingconductor.types.billing_group_cost_report_list

        out["billing_group_cost_reports"] = (
            capo_billingconductor.types.billing_group_cost_report_list._deserialize_json(
                data["BillingGroupCostReports"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
