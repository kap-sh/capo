"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeSpotDatafeedSubscriptionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.spot_datafeed_subscription


class DescribeSpotDatafeedSubscriptionResult(TypedDict, closed=True):
    spot_datafeed_subscription: NotRequired[
        "capo_ec2.types.spot_datafeed_subscription.SpotDatafeedSubscription"
    ]
    """<p>The Spot Instance data feed subscription.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeSpotDatafeedSubscriptionResult:
    out: DescribeSpotDatafeedSubscriptionResult = {}  # type: ignore[typeddict-item]
    child_spot_datafeed_subscription = el.find("spotDatafeedSubscription")
    if child_spot_datafeed_subscription is not None:
        import capo_ec2.types.spot_datafeed_subscription

        out["spot_datafeed_subscription"] = (
            capo_ec2.types.spot_datafeed_subscription._deserialize_ec2_query(
                child_spot_datafeed_subscription
            )
        )
    return out
