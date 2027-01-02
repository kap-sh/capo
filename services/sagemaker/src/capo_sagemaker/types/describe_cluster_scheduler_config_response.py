"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeClusterSchedulerConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_arn
    import capo_sagemaker.types.cluster_scheduler_config_arn
    import capo_sagemaker.types.cluster_scheduler_config_id
    import capo_sagemaker.types.entity_description
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.scheduler_config
    import capo_sagemaker.types.scheduler_resource_status
    import capo_sagemaker.types.status_details_map
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.user_context


class DescribeClusterSchedulerConfigResponse(TypedDict, closed=True):
    cluster_scheduler_config_arn: NotRequired[
        "capo_sagemaker.types.cluster_scheduler_config_arn.ClusterSchedulerConfigArn"
    ]
    """<p>ARN of the cluster policy.</p>"""
    cluster_scheduler_config_id: NotRequired[
        "capo_sagemaker.types.cluster_scheduler_config_id.ClusterSchedulerConfigId"
    ]
    """<p>ID of the cluster policy.</p>"""
    name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>Name of the cluster policy.</p>"""
    cluster_scheduler_config_version: NotRequired[
        "capo_sagemaker.types.integer.Integer"
    ]
    """<p>Version of the cluster policy.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.scheduler_resource_status.SchedulerResourceStatus"
    ]
    """<p>Status of the cluster policy.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>Failure reason of the cluster policy.</p>"""
    status_details: NotRequired[
        "capo_sagemaker.types.status_details_map.StatusDetailsMap"
    ]
    """<p>Additional details about the status of the cluster policy. This field provides context when the policy is in a non-active state, such as during creation, updates, or if failures occur.</p>"""
    cluster_arn: NotRequired["capo_sagemaker.types.cluster_arn.ClusterArn"]
    """<p>ARN of the cluster where the cluster policy is applied.</p>"""
    scheduler_config: NotRequired[
        "capo_sagemaker.types.scheduler_config.SchedulerConfig"
    ]
    """<p>Cluster policy configuration. This policy is used for task prioritization and fair-share allocation. This helps prioritize critical workloads and distributes idle compute across entities.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.entity_description.EntityDescription"
    ]
    """<p>Description of the cluster policy.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Creation time of the cluster policy.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Last modified time of the cluster policy.</p>"""
    last_modified_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeClusterSchedulerConfigResponse:
    out: DescribeClusterSchedulerConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClusterSchedulerConfigArn") is not None:
        out["cluster_scheduler_config_arn"] = data["ClusterSchedulerConfigArn"]
    if data.get("ClusterSchedulerConfigId") is not None:
        out["cluster_scheduler_config_id"] = data["ClusterSchedulerConfigId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ClusterSchedulerConfigVersion") is not None:
        out["cluster_scheduler_config_version"] = data["ClusterSchedulerConfigVersion"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.scheduler_resource_status

        out["status"] = (
            capo_sagemaker.types.scheduler_resource_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("StatusDetails") is not None:
        import capo_sagemaker.types.status_details_map

        out["status_details"] = (
            capo_sagemaker.types.status_details_map._deserialize_aws_json_1_1(
                data["StatusDetails"]
            )
        )
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("SchedulerConfig") is not None:
        import capo_sagemaker.types.scheduler_config

        out["scheduler_config"] = (
            capo_sagemaker.types.scheduler_config._deserialize_aws_json_1_1(
                data["SchedulerConfig"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("LastModifiedBy") is not None:
        import capo_sagemaker.types.user_context

        out["last_modified_by"] = (
            capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
                data["LastModifiedBy"]
            )
        )
    return out
