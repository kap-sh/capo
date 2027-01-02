"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateOptimizationJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.optimization_job_arn


class CreateOptimizationJobResponse(TypedDict, closed=True):
    optimization_job_arn: NotRequired[
        "capo_sagemaker.types.optimization_job_arn.OptimizationJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the optimization job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateOptimizationJobResponse:
    out: CreateOptimizationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("OptimizationJobArn") is not None:
        out["optimization_job_arn"] = data["OptimizationJobArn"]
    return out
