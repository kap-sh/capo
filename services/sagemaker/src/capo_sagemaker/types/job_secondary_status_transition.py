"""Generated from Smithy shape ``com.amazonaws.sagemaker#JobSecondaryStatusTransition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.job_secondary_status
    import capo_sagemaker.types.string
    import capo_sagemaker.types.timestamp


class JobSecondaryStatusTransition(TypedDict, closed=True):
    status: NotRequired["capo_sagemaker.types.job_secondary_status.JobSecondaryStatus"]
    """<p>The secondary status of the job at this transition point.</p>"""
    start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the status transition started.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the status transition ended.</p>"""
    status_message: NotRequired["capo_sagemaker.types.string.String"]
    """<p>A detailed message about the status transition.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> JobSecondaryStatusTransition:
    out: JobSecondaryStatusTransition = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.job_secondary_status

        out["status"] = (
            capo_sagemaker.types.job_secondary_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["start_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
