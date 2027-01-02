"""Generated from Smithy shape ``com.amazonaws.glue#RunMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.message_string


class RunMetrics(TypedDict, closed=True):
    number_of_bytes_compacted: NotRequired[
        "capo_glue.types.message_string.MessageString"
    ]
    """<p>The number of bytes removed by the compaction job run.</p>"""
    number_of_files_compacted: NotRequired[
        "capo_glue.types.message_string.MessageString"
    ]
    """<p>The number of files removed by the compaction job run.</p>"""
    number_of_dpus: NotRequired["capo_glue.types.message_string.MessageString"]
    """<p>The number of DPUs consumed by the job, rounded up to the nearest whole number.</p>"""
    job_duration_in_hour: NotRequired["capo_glue.types.message_string.MessageString"]
    """<p>The duration of the job in hours.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RunMetrics:
    out: RunMetrics = {}  # type: ignore[typeddict-item]
    if data.get("NumberOfBytesCompacted") is not None:
        out["number_of_bytes_compacted"] = data["NumberOfBytesCompacted"]
    if data.get("NumberOfFilesCompacted") is not None:
        out["number_of_files_compacted"] = data["NumberOfFilesCompacted"]
    if data.get("NumberOfDpus") is not None:
        out["number_of_dpus"] = data["NumberOfDpus"]
    if data.get("JobDurationInHour") is not None:
        out["job_duration_in_hour"] = data["JobDurationInHour"]
    return out
