"""Generated from Smithy shape ``com.amazonaws.sagemaker#SelectiveExecutionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.pipeline_execution_arn


class SelectiveExecutionResult(TypedDict, closed=True):
    source_pipeline_execution_arn: NotRequired[
        "capo_sagemaker.types.pipeline_execution_arn.PipelineExecutionArn"
    ]
    """<p>The ARN from an execution of the current pipeline.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SelectiveExecutionResult:
    out: SelectiveExecutionResult = {}  # type: ignore[typeddict-item]
    if data.get("SourcePipelineExecutionArn") is not None:
        out["source_pipeline_execution_arn"] = data["SourcePipelineExecutionArn"]
    return out
