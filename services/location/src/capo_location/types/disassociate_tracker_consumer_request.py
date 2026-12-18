"""Generated from Smithy shape ``com.amazonaws.location#DisassociateTrackerConsumerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_location.types.arn
    import capo_location.types.resource_name


class DisassociateTrackerConsumerRequest(TypedDict, closed=True):
    tracker_name: "capo_location.types.resource_name.ResourceName"
    """<p>The name of the tracker resource to be dissociated from the consumer.</p>"""
    consumer_arn: "capo_location.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) for the geofence collection to be disassociated from the tracker resource. Used when you need to specify a resource across all Amazon Web Services. </p> <ul> <li> <p>Format example: <code>arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollectionConsumer</code> </p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: DisassociateTrackerConsumerRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociateTrackerConsumerRequest:
    out: DisassociateTrackerConsumerRequest = {}  # type: ignore[typeddict-item]
    if data.get("TrackerName") is not None:
        out["tracker_name"] = data["TrackerName"]
    else:
        out["tracker_name"] = ""
    if data.get("ConsumerArn") is not None:
        out["consumer_arn"] = data["ConsumerArn"]
    else:
        out["consumer_arn"] = ""
    return out
