"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#Subscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.box_long


class Subscription(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the subscription.</p>"""
    type: NotRequired["str"]
    """<p>The type of subscription. The type can be subscription-included with Amazon EC2, Bring Your Own Subscription model (BYOS), or from the Amazon Web Services Marketplace. Certain subscriptions may use licensing from the Amazon Web Services Marketplace as well as OS licensing from Amazon EC2 or BYOS.</p>"""
    instance_count: NotRequired[
        "capo_license_manager_linux_subscriptions.types.box_long.BoxLong"
    ]
    """<p>The total amount of running instances using this subscription.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Subscription:
    out: Subscription = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("InstanceCount") is not None:
        out["instance_count"] = data["InstanceCount"]
    return out
