"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterSharedEnvironmentConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy
    import capo_sagemaker.types.f_sx_lustre_config


class ClusterSharedEnvironmentConfigDetails(TypedDict, closed=True):
    current_f_sx_lustre_config: NotRequired[
        "capo_sagemaker.types.f_sx_lustre_config.FSxLustreConfig"
    ]
    """<p>The current Amazon FSx for Lustre file system configuration in the shared environment.</p>"""
    desired_f_sx_lustre_config: NotRequired[
        "capo_sagemaker.types.f_sx_lustre_config.FSxLustreConfig"
    ]
    """<p>The desired Amazon FSx for Lustre file system configuration in the shared environment.</p>"""
    current_f_sx_lustre_deletion_policy: NotRequired[
        "capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy.ClusterFSxLustreDeletionPolicy"
    ]
    """<p>The current deletion policy for the Amazon FSx for Lustre file system in the shared environment.</p>"""
    desired_f_sx_lustre_deletion_policy: NotRequired[
        "capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy.ClusterFSxLustreDeletionPolicy"
    ]
    """<p>The desired deletion policy for the Amazon FSx for Lustre file system in the shared environment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterSharedEnvironmentConfigDetails:
    out: ClusterSharedEnvironmentConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("CurrentFSxLustreConfig") is not None:
        import capo_sagemaker.types.f_sx_lustre_config

        out["current_f_sx_lustre_config"] = (
            capo_sagemaker.types.f_sx_lustre_config._deserialize_aws_json_1_1(
                data["CurrentFSxLustreConfig"]
            )
        )
    if data.get("DesiredFSxLustreConfig") is not None:
        import capo_sagemaker.types.f_sx_lustre_config

        out["desired_f_sx_lustre_config"] = (
            capo_sagemaker.types.f_sx_lustre_config._deserialize_aws_json_1_1(
                data["DesiredFSxLustreConfig"]
            )
        )
    if data.get("CurrentFSxLustreDeletionPolicy") is not None:
        import capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy

        out["current_f_sx_lustre_deletion_policy"] = (
            capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy._deserialize_aws_json_1_1(
                data["CurrentFSxLustreDeletionPolicy"]
            )
        )
    if data.get("DesiredFSxLustreDeletionPolicy") is not None:
        import capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy

        out["desired_f_sx_lustre_deletion_policy"] = (
            capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy._deserialize_aws_json_1_1(
                data["DesiredFSxLustreDeletionPolicy"]
            )
        )
    return out
