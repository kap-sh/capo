"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_arn
    import capo_sagemaker.types.cluster_auto_scaling_config_output
    import capo_sagemaker.types.cluster_instance_group_details_list
    import capo_sagemaker.types.cluster_name
    import capo_sagemaker.types.cluster_node_provisioning_mode
    import capo_sagemaker.types.cluster_node_recovery
    import capo_sagemaker.types.cluster_orchestrator
    import capo_sagemaker.types.cluster_restricted_instance_group_details_list
    import capo_sagemaker.types.cluster_restricted_instance_groups_config_output
    import capo_sagemaker.types.cluster_status
    import capo_sagemaker.types.cluster_tiered_storage_config
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.string
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.vpc_config


class DescribeClusterResponse(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_sagemaker.types.cluster_arn.ClusterArn"]
    """<p>The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster.</p>"""
    cluster_name: NotRequired["capo_sagemaker.types.cluster_name.ClusterName"]
    """<p>The name of the SageMaker HyperPod cluster.</p>"""
    cluster_status: NotRequired["capo_sagemaker.types.cluster_status.ClusterStatus"]
    """<p>The status of the SageMaker HyperPod cluster.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the SageMaker Cluster is created.</p>"""
    failure_message: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The failure message of the SageMaker HyperPod cluster.</p>"""
    instance_groups: NotRequired[
        "capo_sagemaker.types.cluster_instance_group_details_list.ClusterInstanceGroupDetailsList"
    ]
    """<p>The instance groups of the SageMaker HyperPod cluster.</p>"""
    restricted_instance_groups: NotRequired[
        "capo_sagemaker.types.cluster_restricted_instance_group_details_list.ClusterRestrictedInstanceGroupDetailsList"
    ]
    """<p>The specialized instance groups for training models like Amazon Nova to be created in the SageMaker HyperPod cluster.</p>"""
    restricted_instance_groups_config: NotRequired[
        "capo_sagemaker.types.cluster_restricted_instance_groups_config_output.ClusterRestrictedInstanceGroupsConfigOutput"
    ]
    """<p>The configuration for the restricted instance groups (RIG) in the SageMaker HyperPod cluster.</p>"""
    vpc_config: NotRequired["capo_sagemaker.types.vpc_config.VpcConfig"]
    orchestrator: NotRequired[
        "capo_sagemaker.types.cluster_orchestrator.ClusterOrchestrator"
    ]
    """<p>The type of orchestrator used for the SageMaker HyperPod cluster. </p>"""
    tiered_storage_config: NotRequired[
        "capo_sagemaker.types.cluster_tiered_storage_config.ClusterTieredStorageConfig"
    ]
    """<p>The current configuration for managed tier checkpointing on the HyperPod cluster. For example, this shows whether the feature is enabled and the percentage of cluster memory allocated for checkpoint storage.</p>"""
    node_recovery: NotRequired[
        "capo_sagemaker.types.cluster_node_recovery.ClusterNodeRecovery"
    ]
    """<p>The node recovery mode configured for the SageMaker HyperPod cluster.</p>"""
    node_provisioning_mode: NotRequired[
        "capo_sagemaker.types.cluster_node_provisioning_mode.ClusterNodeProvisioningMode"
    ]
    """<p>The mode used for provisioning nodes in the cluster.</p>"""
    cluster_role: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that HyperPod uses for cluster autoscaling operations.</p>"""
    auto_scaling: NotRequired[
        "capo_sagemaker.types.cluster_auto_scaling_config_output.ClusterAutoScalingConfigOutput"
    ]
    """<p>The current autoscaling configuration and status for the autoscaler.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeClusterResponse:
    out: DescribeClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("ClusterName") is not None:
        out["cluster_name"] = data["ClusterName"]
    if data.get("ClusterStatus") is not None:
        import capo_sagemaker.types.cluster_status

        out["cluster_status"] = (
            capo_sagemaker.types.cluster_status._deserialize_aws_json_1_1(
                data["ClusterStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    if data.get("InstanceGroups") is not None:
        import capo_sagemaker.types.cluster_instance_group_details_list

        out["instance_groups"] = (
            capo_sagemaker.types.cluster_instance_group_details_list._deserialize_aws_json_1_1(
                data["InstanceGroups"]
            )
        )
    if data.get("RestrictedInstanceGroups") is not None:
        import capo_sagemaker.types.cluster_restricted_instance_group_details_list

        out["restricted_instance_groups"] = (
            capo_sagemaker.types.cluster_restricted_instance_group_details_list._deserialize_aws_json_1_1(
                data["RestrictedInstanceGroups"]
            )
        )
    if data.get("RestrictedInstanceGroupsConfig") is not None:
        import capo_sagemaker.types.cluster_restricted_instance_groups_config_output

        out["restricted_instance_groups_config"] = (
            capo_sagemaker.types.cluster_restricted_instance_groups_config_output._deserialize_aws_json_1_1(
                data["RestrictedInstanceGroupsConfig"]
            )
        )
    if data.get("VpcConfig") is not None:
        import capo_sagemaker.types.vpc_config

        out["vpc_config"] = capo_sagemaker.types.vpc_config._deserialize_aws_json_1_1(
            data["VpcConfig"]
        )
    if data.get("Orchestrator") is not None:
        import capo_sagemaker.types.cluster_orchestrator

        out["orchestrator"] = (
            capo_sagemaker.types.cluster_orchestrator._deserialize_aws_json_1_1(
                data["Orchestrator"]
            )
        )
    if data.get("TieredStorageConfig") is not None:
        import capo_sagemaker.types.cluster_tiered_storage_config

        out["tiered_storage_config"] = (
            capo_sagemaker.types.cluster_tiered_storage_config._deserialize_aws_json_1_1(
                data["TieredStorageConfig"]
            )
        )
    if data.get("NodeRecovery") is not None:
        import capo_sagemaker.types.cluster_node_recovery

        out["node_recovery"] = (
            capo_sagemaker.types.cluster_node_recovery._deserialize_aws_json_1_1(
                data["NodeRecovery"]
            )
        )
    if data.get("NodeProvisioningMode") is not None:
        import capo_sagemaker.types.cluster_node_provisioning_mode

        out["node_provisioning_mode"] = (
            capo_sagemaker.types.cluster_node_provisioning_mode._deserialize_aws_json_1_1(
                data["NodeProvisioningMode"]
            )
        )
    if data.get("ClusterRole") is not None:
        out["cluster_role"] = data["ClusterRole"]
    if data.get("AutoScaling") is not None:
        import capo_sagemaker.types.cluster_auto_scaling_config_output

        out["auto_scaling"] = (
            capo_sagemaker.types.cluster_auto_scaling_config_output._deserialize_aws_json_1_1(
                data["AutoScaling"]
            )
        )
    return out
