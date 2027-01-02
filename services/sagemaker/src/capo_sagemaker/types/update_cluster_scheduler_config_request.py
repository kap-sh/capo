"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateClusterSchedulerConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_scheduler_config_id
    import capo_sagemaker.types.entity_description
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.scheduler_config


class UpdateClusterSchedulerConfigRequest(TypedDict, closed=True):
    cluster_scheduler_config_id: NotRequired[
        "capo_sagemaker.types.cluster_scheduler_config_id.ClusterSchedulerConfigId"
    ]
    """<p>ID of the cluster policy.</p>"""
    target_version: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>Target version.</p>"""
    scheduler_config: NotRequired[
        "capo_sagemaker.types.scheduler_config.SchedulerConfig"
    ]
    """<p>Cluster policy configuration.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.entity_description.EntityDescription"
    ]
    """<p>Description of the cluster policy.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateClusterSchedulerConfigRequest) -> dict:
    out: dict = {}
    if "cluster_scheduler_config_id" in value:
        out["ClusterSchedulerConfigId"] = value["cluster_scheduler_config_id"]
    if "target_version" in value:
        out["TargetVersion"] = value["target_version"]
    if "scheduler_config" in value:
        import capo_sagemaker.types.scheduler_config

        out["SchedulerConfig"] = (
            capo_sagemaker.types.scheduler_config._serialize_aws_json_1_1(
                value["scheduler_config"]
            )
        )
    if "description" in value:
        out["Description"] = value["description"]
    return out
