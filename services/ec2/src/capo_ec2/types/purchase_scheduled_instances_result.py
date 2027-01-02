"""Generated from Smithy shape ``com.amazonaws.ec2#PurchaseScheduledInstancesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.purchased_scheduled_instance_set


class PurchaseScheduledInstancesResult(TypedDict, closed=True):
    scheduled_instance_set: NotRequired[
        "capo_ec2.types.purchased_scheduled_instance_set.PurchasedScheduledInstanceSet"
    ]
    """<p>Information about the Scheduled Instances.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PurchaseScheduledInstancesResult:
    out: PurchaseScheduledInstancesResult = {}  # type: ignore[typeddict-item]
    child_scheduled_instance_set = el.find("scheduledInstanceSet")
    if child_scheduled_instance_set is not None:
        import capo_ec2.types.purchased_scheduled_instance_set

        out["scheduled_instance_set"] = (
            capo_ec2.types.purchased_scheduled_instance_set._deserialize_ec2_query(
                child_scheduled_instance_set
            )
        )
    return out
