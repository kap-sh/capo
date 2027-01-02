"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringResources``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_cluster_config


class MonitoringResources(TypedDict, closed=True):
    cluster_config: NotRequired[
        "capo_sagemaker.types.monitoring_cluster_config.MonitoringClusterConfig"
    ]
    """<p>The configuration for the cluster resources used to run the processing job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonitoringResources) -> dict:
    out: dict = {}
    if "cluster_config" in value:
        import capo_sagemaker.types.monitoring_cluster_config

        out["ClusterConfig"] = (
            capo_sagemaker.types.monitoring_cluster_config._serialize_aws_json_1_1(
                value["cluster_config"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> MonitoringResources:
    out: MonitoringResources = {}  # type: ignore[typeddict-item]
    if data.get("ClusterConfig") is not None:
        import capo_sagemaker.types.monitoring_cluster_config

        out["cluster_config"] = (
            capo_sagemaker.types.monitoring_cluster_config._deserialize_aws_json_1_1(
                data["ClusterConfig"]
            )
        )
    return out
