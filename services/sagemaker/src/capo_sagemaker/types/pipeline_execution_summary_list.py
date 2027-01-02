"""Generated from Smithy shape ``com.amazonaws.sagemaker#PipelineExecutionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.pipeline_execution_summary

PipelineExecutionSummaryList: TypeAlias = list[
    "capo_sagemaker.types.pipeline_execution_summary.PipelineExecutionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PipelineExecutionSummaryList:
    import capo_sagemaker.types.pipeline_execution_summary

    out: PipelineExecutionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.pipeline_execution_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
