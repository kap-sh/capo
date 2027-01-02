"""Generated from Smithy shape ``com.amazonaws.iot#CreateBillingGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.billing_group_arn
    import capo_iot.types.billing_group_id
    import capo_iot.types.billing_group_name


class CreateBillingGroupResponse(TypedDict, closed=True):
    billing_group_name: NotRequired[
        "capo_iot.types.billing_group_name.BillingGroupName"
    ]
    """<p>The name you gave to the billing group.</p>"""
    billing_group_arn: NotRequired["capo_iot.types.billing_group_arn.BillingGroupArn"]
    """<p>The ARN of the billing group.</p>"""
    billing_group_id: NotRequired["capo_iot.types.billing_group_id.BillingGroupId"]
    """<p>The ID of the billing group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateBillingGroupResponse:
    out: CreateBillingGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("billingGroupName") is not None:
        out["billing_group_name"] = data["billingGroupName"]
    if data.get("billingGroupArn") is not None:
        out["billing_group_arn"] = data["billingGroupArn"]
    if data.get("billingGroupId") is not None:
        out["billing_group_id"] = data["billingGroupId"]
    return out
