"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterRestrictedInstanceGroupsConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_shared_environment_config_details


class ClusterRestrictedInstanceGroupsConfigOutput(TypedDict, closed=True):
    shared_environment_config: NotRequired[
        "capo_sagemaker.types.cluster_shared_environment_config_details.ClusterSharedEnvironmentConfigDetails"
    ]
    """<p>The shared environment configuration details for the restricted instance groups (RIG).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ClusterRestrictedInstanceGroupsConfigOutput:
    out: ClusterRestrictedInstanceGroupsConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("SharedEnvironmentConfig") is not None:
        import capo_sagemaker.types.cluster_shared_environment_config_details

        out["shared_environment_config"] = (
            capo_sagemaker.types.cluster_shared_environment_config_details._deserialize_aws_json_1_1(
                data["SharedEnvironmentConfig"]
            )
        )
    return out
