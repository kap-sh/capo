"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#LastRecorderStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.job_status_details
    import capo_kinesis_video.types.recorder_status
    import capo_kinesis_video.types.timestamp


class LastRecorderStatus(TypedDict, closed=True):
    job_status_details: NotRequired[
        "capo_kinesis_video.types.job_status_details.JobStatusDetails"
    ]
    """<p>A description of a recorder job’s latest status.</p>"""
    last_collected_time: NotRequired["capo_kinesis_video.types.timestamp.Timestamp"]
    """<p>The timestamp at which the recorder job was last executed and media stored to local disk.</p>"""
    last_updated_time: NotRequired["capo_kinesis_video.types.timestamp.Timestamp"]
    """<p>The timestamp at which the recorder status was last updated.</p>"""
    recorder_status: NotRequired[
        "capo_kinesis_video.types.recorder_status.RecorderStatus"
    ]
    """<p>The status of the latest recorder job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LastRecorderStatus:
    out: LastRecorderStatus = {}  # type: ignore[typeddict-item]
    if data.get("JobStatusDetails") is not None:
        out["job_status_details"] = data["JobStatusDetails"]
    if data.get("LastCollectedTime") is not None:
        import capo_kinesis_video.types.timestamp

        out["last_collected_time"] = (
            capo_kinesis_video.types.timestamp._deserialize_json(
                data["LastCollectedTime"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_kinesis_video.types.timestamp

        out["last_updated_time"] = capo_kinesis_video.types.timestamp._deserialize_json(
            data["LastUpdatedTime"]
        )
    if data.get("RecorderStatus") is not None:
        import capo_kinesis_video.types.recorder_status

        out["recorder_status"] = (
            capo_kinesis_video.types.recorder_status._deserialize_json(
                data["RecorderStatus"]
            )
        )
    return out
