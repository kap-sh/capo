"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribePipelineDefinitionForExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.pipeline_definition
    import capo_sagemaker.types.timestamp


class DescribePipelineDefinitionForExecutionResponse(TypedDict, closed=True):
    pipeline_definition: NotRequired[
        "capo_sagemaker.types.pipeline_definition.PipelineDefinition"
    ]
    """<p>The JSON pipeline definition.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the pipeline was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribePipelineDefinitionForExecutionResponse:
    out: DescribePipelineDefinitionForExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("PipelineDefinition") is not None:
        out["pipeline_definition"] = data["PipelineDefinition"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out
