"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_summary

InferenceComponentSummaryList: TypeAlias = list[
    "capo_sagemaker.types.inference_component_summary.InferenceComponentSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InferenceComponentSummaryList:
    import capo_sagemaker.types.inference_component_summary

    out: InferenceComponentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.inference_component_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
