"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterInstanceRequirementDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_instance_types


class ClusterInstanceRequirementDetails(TypedDict, closed=True):
    current_instance_types: NotRequired[
        "capo_sagemaker.types.cluster_instance_types.ClusterInstanceTypes"
    ]
    """<p>The instance types currently in use by the instance group.</p>"""
    desired_instance_types: NotRequired[
        "capo_sagemaker.types.cluster_instance_types.ClusterInstanceTypes"
    ]
    """<p>The desired instance types for the instance group, as specified in the most recent update request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterInstanceRequirementDetails:
    out: ClusterInstanceRequirementDetails = {}  # type: ignore[typeddict-item]
    if data.get("CurrentInstanceTypes") is not None:
        import capo_sagemaker.types.cluster_instance_types

        out["current_instance_types"] = (
            capo_sagemaker.types.cluster_instance_types._deserialize_aws_json_1_1(
                data["CurrentInstanceTypes"]
            )
        )
    if data.get("DesiredInstanceTypes") is not None:
        import capo_sagemaker.types.cluster_instance_types

        out["desired_instance_types"] = (
            capo_sagemaker.types.cluster_instance_types._deserialize_aws_json_1_1(
                data["DesiredInstanceTypes"]
            )
        )
    return out
