"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_specification

InferenceComponentSpecificationList: TypeAlias = list[
    "capo_sagemaker.types.inference_component_specification.InferenceComponentSpecification"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InferenceComponentSpecificationList) -> list:
    import capo_sagemaker.types.inference_component_specification

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.inference_component_specification._serialize_aws_json_1_1(
                item
            )
        )
    return out
