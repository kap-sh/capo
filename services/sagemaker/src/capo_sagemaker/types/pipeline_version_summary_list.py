"""Generated from Smithy shape ``com.amazonaws.sagemaker#PipelineVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.pipeline_version_summary

PipelineVersionSummaryList: TypeAlias = list[
    "capo_sagemaker.types.pipeline_version_summary.PipelineVersionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PipelineVersionSummaryList:
    import capo_sagemaker.types.pipeline_version_summary

    out: PipelineVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.pipeline_version_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
