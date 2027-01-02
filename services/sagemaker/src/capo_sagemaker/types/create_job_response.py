"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.job_arn


class CreateJobResponse(TypedDict, closed=True):
    job_arn: NotRequired["capo_sagemaker.types.job_arn.JobArn"]
    """<p>The Amazon Resource Name (ARN) of the job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateJobResponse:
    out: CreateJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobArn") is not None:
        out["job_arn"] = data["JobArn"]
    return out
