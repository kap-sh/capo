"""Generated from Smithy shape ``com.amazonaws.iotdataplane#RetainedMessageSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_data_plane.types.payload_size
    import capo_iot_data_plane.types.qos
    import capo_iot_data_plane.types.timestamp
    import capo_iot_data_plane.types.topic


class RetainedMessageSummary(TypedDict, closed=True):
    topic: NotRequired["capo_iot_data_plane.types.topic.Topic"]
    """<p>The topic name to which the retained message was published.</p>"""
    payload_size: "capo_iot_data_plane.types.payload_size.PayloadSize"
    """<p>The size of the retained message's payload in bytes.</p>"""
    qos: "capo_iot_data_plane.types.qos.Qos"
    """<p>The quality of service (QoS) level used to publish the retained message.</p>"""
    last_modified_time: "capo_iot_data_plane.types.timestamp.Timestamp"
    """<p>The Epoch date and time, in milliseconds, when the retained message was stored by IoT.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetainedMessageSummary:
    out: RetainedMessageSummary = {}  # type: ignore[typeddict-item]
    if data.get("topic") is not None:
        out["topic"] = data["topic"]
    if data.get("payloadSize") is not None:
        out["payload_size"] = data["payloadSize"]
    else:
        out["payload_size"] = 0
    if data.get("qos") is not None:
        out["qos"] = data["qos"]
    else:
        out["qos"] = 0
    if data.get("lastModifiedTime") is not None:
        out["last_modified_time"] = data["lastModifiedTime"]
    else:
        out["last_modified_time"] = 0
    return out
