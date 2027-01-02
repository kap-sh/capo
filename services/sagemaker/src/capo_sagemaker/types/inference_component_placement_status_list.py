"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentPlacementStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_placement_status

InferenceComponentPlacementStatusList: TypeAlias = list[
    "capo_sagemaker.types.inference_component_placement_status.InferenceComponentPlacementStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InferenceComponentPlacementStatusList:
    import capo_sagemaker.types.inference_component_placement_status

    out: InferenceComponentPlacementStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.inference_component_placement_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
