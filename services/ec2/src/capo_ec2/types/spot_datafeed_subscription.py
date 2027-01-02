"""Generated from Smithy shape ``com.amazonaws.ec2#SpotDatafeedSubscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.datafeed_subscription_state
    import capo_ec2.types.spot_instance_state_fault
    import capo_ec2.types.string


class SpotDatafeedSubscription(TypedDict, closed=True):
    bucket: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the Amazon S3 bucket where the Spot Instance data feed is located.</p>"""
    fault: NotRequired[
        "capo_ec2.types.spot_instance_state_fault.SpotInstanceStateFault"
    ]
    """<p>The fault codes for the Spot Instance request, if any.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID of the account.</p>"""
    prefix: NotRequired["capo_ec2.types.string.String"]
    """<p>The prefix for the data feed files.</p>"""
    state: NotRequired[
        "capo_ec2.types.datafeed_subscription_state.DatafeedSubscriptionState"
    ]
    """<p>The state of the Spot Instance data feed subscription.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SpotDatafeedSubscription:
    out: SpotDatafeedSubscription = {}  # type: ignore[typeddict-item]
    child_bucket = el.find("bucket")
    if child_bucket is not None:
        out["bucket"] = str(child_bucket.text or "")
    child_fault = el.find("fault")
    if child_fault is not None:
        import capo_ec2.types.spot_instance_state_fault

        out["fault"] = capo_ec2.types.spot_instance_state_fault._deserialize_ec2_query(
            child_fault
        )
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_prefix = el.find("prefix")
    if child_prefix is not None:
        out["prefix"] = str(child_prefix.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.datafeed_subscription_state

        out["state"] = (
            capo_ec2.types.datafeed_subscription_state._deserialize_ec2_query(
                child_state
            )
        )
    return out
