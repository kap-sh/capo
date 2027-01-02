"""Generated from Smithy shape ``com.amazonaws.sagemaker#TransformJobStepMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.transform_job_arn


class TransformJobStepMetadata(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.transform_job_arn.TransformJobArn"]
    """<p>The Amazon Resource Name (ARN) of the transform job that was run by this step execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TransformJobStepMetadata:
    out: TransformJobStepMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
