"""Generated from Smithy shape ``com.amazonaws.iot#CreateStreamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.stream_arn
    import capo_iot.types.stream_description
    import capo_iot.types.stream_id
    import capo_iot.types.stream_version


class CreateStreamResponse(TypedDict, closed=True):
    stream_id: NotRequired["capo_iot.types.stream_id.StreamId"]
    """<p>The stream ID.</p>"""
    stream_arn: NotRequired["capo_iot.types.stream_arn.StreamArn"]
    """<p>The stream ARN.</p>"""
    description: NotRequired["capo_iot.types.stream_description.StreamDescription"]
    """<p>A description of the stream.</p>"""
    stream_version: NotRequired["capo_iot.types.stream_version.StreamVersion"]
    """<p>The version of the stream.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateStreamResponse:
    out: CreateStreamResponse = {}  # type: ignore[typeddict-item]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    if data.get("streamArn") is not None:
        out["stream_arn"] = data["streamArn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("streamVersion") is not None:
        out["stream_version"] = data["streamVersion"]
    return out
