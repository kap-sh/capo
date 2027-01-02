"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProductionVariantManagedInstanceScaling``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.managed_instance_scaling_max_instance_count
    import capo_sagemaker.types.managed_instance_scaling_min_instance_count
    import capo_sagemaker.types.managed_instance_scaling_status
    import capo_sagemaker.types.production_variant_managed_instance_scaling_scale_in_policy


class ProductionVariantManagedInstanceScaling(TypedDict, closed=True):
    status: NotRequired[
        "capo_sagemaker.types.managed_instance_scaling_status.ManagedInstanceScalingStatus"
    ]
    """<p>Indicates whether managed instance scaling is enabled.</p>"""
    min_instance_count: NotRequired[
        "capo_sagemaker.types.managed_instance_scaling_min_instance_count.ManagedInstanceScalingMinInstanceCount"
    ]
    """<p>The minimum number of instances that the endpoint must retain when it scales down to accommodate a decrease in traffic.</p>"""
    max_instance_count: NotRequired[
        "capo_sagemaker.types.managed_instance_scaling_max_instance_count.ManagedInstanceScalingMaxInstanceCount"
    ]
    """<p>The maximum number of instances that the endpoint can provision when it scales up to accommodate an increase in traffic.</p>"""
    scale_in_policy: NotRequired[
        "capo_sagemaker.types.production_variant_managed_instance_scaling_scale_in_policy.ProductionVariantManagedInstanceScalingScaleInPolicy"
    ]
    """<p>Configures the scale-in behavior for managed instance scaling.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductionVariantManagedInstanceScaling) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_sagemaker.types.managed_instance_scaling_status

        out["Status"] = (
            capo_sagemaker.types.managed_instance_scaling_status._serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "min_instance_count" in value:
        out["MinInstanceCount"] = value["min_instance_count"]
    if "max_instance_count" in value:
        out["MaxInstanceCount"] = value["max_instance_count"]
    if "scale_in_policy" in value:
        import capo_sagemaker.types.production_variant_managed_instance_scaling_scale_in_policy

        out["ScaleInPolicy"] = (
            capo_sagemaker.types.production_variant_managed_instance_scaling_scale_in_policy._serialize_aws_json_1_1(
                value["scale_in_policy"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ProductionVariantManagedInstanceScaling:
    out: ProductionVariantManagedInstanceScaling = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.managed_instance_scaling_status

        out["status"] = (
            capo_sagemaker.types.managed_instance_scaling_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("MinInstanceCount") is not None:
        out["min_instance_count"] = data["MinInstanceCount"]
    if data.get("MaxInstanceCount") is not None:
        out["max_instance_count"] = data["MaxInstanceCount"]
    if data.get("ScaleInPolicy") is not None:
        import capo_sagemaker.types.production_variant_managed_instance_scaling_scale_in_policy

        out["scale_in_policy"] = (
            capo_sagemaker.types.production_variant_managed_instance_scaling_scale_in_policy._deserialize_aws_json_1_1(
                data["ScaleInPolicy"]
            )
        )
    return out
