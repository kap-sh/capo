"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#BatchDeleteDetectorErrorEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.error_code
    import capo_iot_events_data.types.error_message
    import capo_iot_events_data.types.message_id


class BatchDeleteDetectorErrorEntry(TypedDict, closed=True):
    message_id: NotRequired["capo_iot_events_data.types.message_id.MessageId"]
    """<p>The ID of the message that caused the error. (See the value of the <code>"messageId"</code> in the <a href="https://docs.aws.amazon.com/iotevents/latest/apireference/API_iotevents-data_BatchDeleteDetector.html#iotevents-iotevents-data_BatchDeleteDetector-request-detectors">detectors</a> object of the <code>DeleteDetectorRequest</code>.)</p>"""
    error_code: NotRequired["capo_iot_events_data.types.error_code.ErrorCode"]
    """<p>The error code.</p>"""
    error_message: NotRequired["capo_iot_events_data.types.error_message.ErrorMessage"]
    """<p>A message that describes the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDeleteDetectorErrorEntry:
    out: BatchDeleteDetectorErrorEntry = {}  # type: ignore[typeddict-item]
    if data.get("messageId") is not None:
        out["message_id"] = data["messageId"]
    if data.get("errorCode") is not None:
        import capo_iot_events_data.types.error_code

        out["error_code"] = capo_iot_events_data.types.error_code._deserialize_json(
            data["errorCode"]
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
