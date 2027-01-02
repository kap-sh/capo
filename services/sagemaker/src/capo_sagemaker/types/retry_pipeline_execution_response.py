"""Generated from Smithy shape ``com.amazonaws.sagemaker#RetryPipelineExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.pipeline_execution_arn


class RetryPipelineExecutionResponse(TypedDict, closed=True):
    pipeline_execution_arn: NotRequired[
        "capo_sagemaker.types.pipeline_execution_arn.PipelineExecutionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the pipeline execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RetryPipelineExecutionResponse:
    out: RetryPipelineExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("PipelineExecutionArn") is not None:
        out["pipeline_execution_arn"] = data["PipelineExecutionArn"]
    return out
