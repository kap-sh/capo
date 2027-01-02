"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentRuntimeConfigSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_copy_count
    import capo_sagemaker.types.inference_component_placement_status_list


class InferenceComponentRuntimeConfigSummary(TypedDict, closed=True):
    desired_copy_count: NotRequired[
        "capo_sagemaker.types.inference_component_copy_count.InferenceComponentCopyCount"
    ]
    """<p>The number of runtime copies of the model container that you requested to deploy with the inference component.</p>"""
    current_copy_count: NotRequired[
        "capo_sagemaker.types.inference_component_copy_count.InferenceComponentCopyCount"
    ]
    """<p>The number of runtime copies of the model container that are currently deployed.</p>"""
    placement_status: NotRequired[
        "capo_sagemaker.types.inference_component_placement_status_list.InferenceComponentPlacementStatusList"
    ]
    """<p>The placement status of the inference component across instance types. Shows how the inference component copies are distributed across instance types.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceComponentRuntimeConfigSummary:
    out: InferenceComponentRuntimeConfigSummary = {}  # type: ignore[typeddict-item]
    if data.get("DesiredCopyCount") is not None:
        out["desired_copy_count"] = data["DesiredCopyCount"]
    if data.get("CurrentCopyCount") is not None:
        out["current_copy_count"] = data["CurrentCopyCount"]
    if data.get("PlacementStatus") is not None:
        import capo_sagemaker.types.inference_component_placement_status_list

        out["placement_status"] = (
            capo_sagemaker.types.inference_component_placement_status_list._deserialize_aws_json_1_1(
                data["PlacementStatus"]
            )
        )
    return out
