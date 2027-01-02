"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#DescribeEventBusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.event_bus_arn


class DescribeEventBusRequest(TypedDict, closed=True):
    event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeEventBusRequest) -> dict:
    out: dict = {}
    out["EventBusArn"] = value["event_bus_arn"]
    return out
