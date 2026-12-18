"""Generated from Smithy shape ``com.amazonaws.iot#DescribeStreamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.stream_id


class DescribeStreamRequest(TypedDict, closed=True):
    stream_id: "capo_iot.types.stream_id.StreamId"
    """<p>The stream ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeStreamRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeStreamRequest:
    out: DescribeStreamRequest = {}  # type: ignore[typeddict-item]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    else:
        out["stream_id"] = ""
    return out
