"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentPlacementStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_copy_count
    import capo_sagemaker.types.production_variant_instance_type


class InferenceComponentPlacementStatus(TypedDict, closed=True):
    instance_type: NotRequired[
        "capo_sagemaker.types.production_variant_instance_type.ProductionVariantInstanceType"
    ]
    """<p>The ML compute instance type where the inference component copies are placed.</p>"""
    current_copy_count: NotRequired[
        "capo_sagemaker.types.inference_component_copy_count.InferenceComponentCopyCount"
    ]
    """<p>The number of inference component copies currently placed on instances of this type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceComponentPlacementStatus:
    out: InferenceComponentPlacementStatus = {}  # type: ignore[typeddict-item]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.production_variant_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.production_variant_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("CurrentCopyCount") is not None:
        out["current_copy_count"] = data["CurrentCopyCount"]
    return out
