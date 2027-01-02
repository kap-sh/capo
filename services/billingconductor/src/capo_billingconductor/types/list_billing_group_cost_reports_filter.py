"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListBillingGroupCostReportsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_group_arn_list


class ListBillingGroupCostReportsFilter(TypedDict, closed=True):
    billing_group_arns: NotRequired[
        "capo_billingconductor.types.billing_group_arn_list.BillingGroupArnList"
    ]
    """<p>The list of Amazon Resource Names (ARNs) used to filter billing groups to retrieve reports. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListBillingGroupCostReportsFilter) -> dict:
    out: dict = {}
    if "billing_group_arns" in value:
        import capo_billingconductor.types.billing_group_arn_list

        out["BillingGroupArns"] = (
            capo_billingconductor.types.billing_group_arn_list._serialize_json(
                value["billing_group_arns"]
            )
        )
    return out
