"""Generated from Smithy shape ``com.amazonaws.rekognition#MediaAnalysisJobFailureDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.media_analysis_job_failure_code
    import capo_rekognition.types.string


class MediaAnalysisJobFailureDetails(TypedDict, closed=True):
    code: NotRequired[
        "capo_rekognition.types.media_analysis_job_failure_code.MediaAnalysisJobFailureCode"
    ]
    """<p>Error code for the failed job.</p>"""
    message: NotRequired["capo_rekognition.types.string.String"]
    """<p>Human readable error message.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MediaAnalysisJobFailureDetails:
    out: MediaAnalysisJobFailureDetails = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_rekognition.types.media_analysis_job_failure_code

        out["code"] = (
            capo_rekognition.types.media_analysis_job_failure_code._deserialize_aws_json_1_1(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
