"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterSharedEnvironmentConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy
    import capo_sagemaker.types.f_sx_lustre_config


class ClusterSharedEnvironmentConfig(TypedDict, closed=True):
    f_sx_lustre_deletion_policy: NotRequired[
        "capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy.ClusterFSxLustreDeletionPolicy"
    ]
    """<p>The deletion policy for the Amazon FSx for Lustre file system in the shared environment.</p>"""
    f_sx_lustre_config: NotRequired[
        "capo_sagemaker.types.f_sx_lustre_config.FSxLustreConfig"
    ]
    """<p>Configuration settings for an Amazon FSx for Lustre file system in the shared environment.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterSharedEnvironmentConfig) -> dict:
    out: dict = {}
    if "f_sx_lustre_deletion_policy" in value:
        import capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy

        out["FSxLustreDeletionPolicy"] = (
            capo_sagemaker.types.cluster_f_sx_lustre_deletion_policy._serialize_aws_json_1_1(
                value["f_sx_lustre_deletion_policy"]
            )
        )
    if "f_sx_lustre_config" in value:
        import capo_sagemaker.types.f_sx_lustre_config

        out["FSxLustreConfig"] = (
            capo_sagemaker.types.f_sx_lustre_config._serialize_aws_json_1_1(
                value["f_sx_lustre_config"]
            )
        )
    return out
