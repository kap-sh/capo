"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProcessingJobStepMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.processing_job_arn


class ProcessingJobStepMetadata(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.processing_job_arn.ProcessingJobArn"]
    """<p>The Amazon Resource Name (ARN) of the processing job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProcessingJobStepMetadata:
    out: ProcessingJobStepMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
