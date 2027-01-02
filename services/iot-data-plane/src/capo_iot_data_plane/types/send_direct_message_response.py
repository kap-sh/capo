"""Generated from Smithy shape ``com.amazonaws.iotdataplane#SendDirectMessageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_data_plane.types.response_message
    import capo_iot_data_plane.types.trace_id


class SendDirectMessageResponse(TypedDict, closed=True):
    message: NotRequired["capo_iot_data_plane.types.response_message.ResponseMessage"]
    """<p>The status message indicating the result of the operation.</p>"""
    trace_id: NotRequired["capo_iot_data_plane.types.trace_id.TraceId"]
    """<p>A unique identifier for the request. Include this value when contacting Amazon Web Services Support for troubleshooting.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendDirectMessageResponse:
    out: SendDirectMessageResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("traceId") is not None:
        out["trace_id"] = data["traceId"]
    return out
