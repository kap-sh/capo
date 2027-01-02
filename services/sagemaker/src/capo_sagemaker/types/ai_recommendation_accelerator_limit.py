"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationAcceleratorLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_gpu_count
    import capo_sagemaker.types.ai_recommendation_node_selector


class AIRecommendationAcceleratorLimit(TypedDict, closed=True):
    selector: NotRequired[
        "capo_sagemaker.types.ai_recommendation_node_selector.AIRecommendationNodeSelector"
    ]
    """<p>Which instances the limit applies to.</p>"""
    max_accelerator_devices: NotRequired[
        "capo_sagemaker.types.ai_recommendation_gpu_count.AIRecommendationGpuCount"
    ]
    """<p>The most accelerator devices (GPUs) a recommended deployment on the selected instance type may use in total, across all its instances and model copies. The service chooses how many devices each copy uses within it. At most 8000, the most devices any recommended deployment can use (1000 instances of an 8-device instance type).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationAcceleratorLimit) -> dict:
    out: dict = {}
    if "selector" in value:
        import capo_sagemaker.types.ai_recommendation_node_selector

        out["Selector"] = (
            capo_sagemaker.types.ai_recommendation_node_selector._serialize_aws_json_1_1(
                value["selector"]
            )
        )
    if "max_accelerator_devices" in value:
        out["MaxAcceleratorDevices"] = value["max_accelerator_devices"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationAcceleratorLimit:
    out: AIRecommendationAcceleratorLimit = {}  # type: ignore[typeddict-item]
    if data.get("Selector") is not None:
        import capo_sagemaker.types.ai_recommendation_node_selector

        out["selector"] = (
            capo_sagemaker.types.ai_recommendation_node_selector._deserialize_aws_json_1_1(
                data["Selector"]
            )
        )
    if data.get("MaxAcceleratorDevices") is not None:
        out["max_accelerator_devices"] = data["MaxAcceleratorDevices"]
    return out
