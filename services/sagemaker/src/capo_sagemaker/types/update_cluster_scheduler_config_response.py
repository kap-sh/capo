"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateClusterSchedulerConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_scheduler_config_arn
    import capo_sagemaker.types.integer


class UpdateClusterSchedulerConfigResponse(TypedDict, closed=True):
    cluster_scheduler_config_arn: NotRequired[
        "capo_sagemaker.types.cluster_scheduler_config_arn.ClusterSchedulerConfigArn"
    ]
    """<p>ARN of the cluster policy.</p>"""
    cluster_scheduler_config_version: NotRequired[
        "capo_sagemaker.types.integer.Integer"
    ]
    """<p>Version of the cluster policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateClusterSchedulerConfigResponse:
    out: UpdateClusterSchedulerConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClusterSchedulerConfigArn") is not None:
        out["cluster_scheduler_config_arn"] = data["ClusterSchedulerConfigArn"]
    if data.get("ClusterSchedulerConfigVersion") is not None:
        out["cluster_scheduler_config_version"] = data["ClusterSchedulerConfigVersion"]
    return out
