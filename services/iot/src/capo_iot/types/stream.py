"""Generated from Smithy shape ``com.amazonaws.iot#Stream``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.file_id
    import capo_iot.types.stream_id


class Stream(TypedDict, closed=True):
    stream_id: NotRequired["capo_iot.types.stream_id.StreamId"]
    """<p>The stream ID.</p>"""
    file_id: NotRequired["capo_iot.types.file_id.FileId"]
    """<p>The ID of a file associated with a stream.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Stream) -> dict:
    out: dict = {}
    if "stream_id" in value:
        out["streamId"] = value["stream_id"]
    if "file_id" in value:
        out["fileId"] = value["file_id"]
    return out


def _deserialize_json(data: dict) -> Stream:
    out: Stream = {}  # type: ignore[typeddict-item]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    if data.get("fileId") is not None:
        out["file_id"] = data["fileId"]
    return out
