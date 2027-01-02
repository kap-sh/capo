"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterAutoScalingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_auto_scaler_type
    import capo_sagemaker.types.cluster_auto_scaling_mode


class ClusterAutoScalingConfig(TypedDict, closed=True):
    mode: "capo_sagemaker.types.cluster_auto_scaling_mode.ClusterAutoScalingMode"
    """<p>Describes whether autoscaling is enabled or disabled for the cluster. Valid values are <code>Enable</code> and <code>Disable</code>.</p>"""
    auto_scaler_type: NotRequired[
        "capo_sagemaker.types.cluster_auto_scaler_type.ClusterAutoScalerType"
    ]
    """<p>The type of autoscaler to use. Currently supported value is <code>Karpenter</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterAutoScalingConfig) -> dict:
    out: dict = {}
    import capo_sagemaker.types.cluster_auto_scaling_mode

    out["Mode"] = (
        capo_sagemaker.types.cluster_auto_scaling_mode._serialize_aws_json_1_1(
            value["mode"]
        )
    )
    if "auto_scaler_type" in value:
        import capo_sagemaker.types.cluster_auto_scaler_type

        out["AutoScalerType"] = (
            capo_sagemaker.types.cluster_auto_scaler_type._serialize_aws_json_1_1(
                value["auto_scaler_type"]
            )
        )
    return out
