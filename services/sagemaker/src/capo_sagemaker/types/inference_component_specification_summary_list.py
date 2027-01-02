"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentSpecificationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_specification_summary

InferenceComponentSpecificationSummaryList: TypeAlias = list[
    "capo_sagemaker.types.inference_component_specification_summary.InferenceComponentSpecificationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InferenceComponentSpecificationSummaryList:
    import capo_sagemaker.types.inference_component_specification_summary

    out: InferenceComponentSpecificationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.inference_component_specification_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
