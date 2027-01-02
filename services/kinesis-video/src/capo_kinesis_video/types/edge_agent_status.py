"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#EdgeAgentStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.last_recorder_status
    import capo_kinesis_video.types.last_uploader_status


class EdgeAgentStatus(TypedDict, closed=True):
    last_recorder_status: NotRequired[
        "capo_kinesis_video.types.last_recorder_status.LastRecorderStatus"
    ]
    """<p>The latest status of a stream’s edge recording job.</p>"""
    last_uploader_status: NotRequired[
        "capo_kinesis_video.types.last_uploader_status.LastUploaderStatus"
    ]
    """<p>The latest status of a stream’s edge to cloud uploader job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EdgeAgentStatus:
    out: EdgeAgentStatus = {}  # type: ignore[typeddict-item]
    if data.get("LastRecorderStatus") is not None:
        import capo_kinesis_video.types.last_recorder_status

        out["last_recorder_status"] = (
            capo_kinesis_video.types.last_recorder_status._deserialize_json(
                data["LastRecorderStatus"]
            )
        )
    if data.get("LastUploaderStatus") is not None:
        import capo_kinesis_video.types.last_uploader_status

        out["last_uploader_status"] = (
            capo_kinesis_video.types.last_uploader_status._deserialize_json(
                data["LastUploaderStatus"]
            )
        )
    return out
