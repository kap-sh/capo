"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#DescribeSubscriberRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.subscriber_arn


class DescribeSubscriberRequest(TypedDict, closed=True):
    subscriber_arn: "capo_eventbridgev2.types.subscriber_arn.SubscriberArn"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies a subscriber.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeSubscriberRequest) -> dict:
    out: dict = {}
    out["SubscriberArn"] = value["subscriber_arn"]
    return out
