"""Generated from Smithy shape ``com.amazonaws.iot#AddThingToBillingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.billing_group_arn
    import capo_iot.types.billing_group_name
    import capo_iot.types.thing_arn
    import capo_iot.types.thing_name


class AddThingToBillingGroupRequest(TypedDict, closed=True):
    billing_group_name: NotRequired[
        "capo_iot.types.billing_group_name.BillingGroupName"
    ]
    """<p>The name of the billing group.</p> <note> <p>This call is asynchronous. It might take several seconds for the detachment to propagate.</p> </note>"""
    billing_group_arn: NotRequired["capo_iot.types.billing_group_arn.BillingGroupArn"]
    """<p>The ARN of the billing group.</p>"""
    thing_name: NotRequired["capo_iot.types.thing_name.ThingName"]
    """<p>The name of the thing to be added to the billing group.</p>"""
    thing_arn: NotRequired["capo_iot.types.thing_arn.ThingArn"]
    """<p>The ARN of the thing to be added to the billing group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AddThingToBillingGroupRequest) -> dict:
    out: dict = {}
    if "billing_group_name" in value:
        out["billingGroupName"] = value["billing_group_name"]
    if "billing_group_arn" in value:
        out["billingGroupArn"] = value["billing_group_arn"]
    if "thing_name" in value:
        out["thingName"] = value["thing_name"]
    if "thing_arn" in value:
        out["thingArn"] = value["thing_arn"]
    return out
