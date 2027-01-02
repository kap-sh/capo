"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateProcessingJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.processing_job_arn


class CreateProcessingJobResponse(TypedDict, closed=True):
    processing_job_arn: NotRequired[
        "capo_sagemaker.types.processing_job_arn.ProcessingJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the processing job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateProcessingJobResponse:
    out: CreateProcessingJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProcessingJobArn") is not None:
        out["processing_job_arn"] = data["ProcessingJobArn"]
    return out
