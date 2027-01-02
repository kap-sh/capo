"""Generated from Smithy shape ``com.amazonaws.sagemaker#PipelineSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.pipeline_summary

PipelineSummaryList: TypeAlias = list[
    "capo_sagemaker.types.pipeline_summary.PipelineSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PipelineSummaryList:
    import capo_sagemaker.types.pipeline_summary

    out: PipelineSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.pipeline_summary._deserialize_aws_json_1_1(item)
        )
    return out
