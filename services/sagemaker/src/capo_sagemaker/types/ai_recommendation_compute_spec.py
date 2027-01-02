"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationComputeSpec``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_capacity_reservation_config
    import capo_sagemaker.types.ai_recommendation_cluster_config
    import capo_sagemaker.types.ai_recommendation_instance_type_list
    import capo_sagemaker.types.ai_recommendation_resource_limits


class AIRecommendationComputeSpec(TypedDict, closed=True):
    instance_types: NotRequired[
        "capo_sagemaker.types.ai_recommendation_instance_type_list.AIRecommendationInstanceTypeList"
    ]
    """<p>The list of instance types to consider for recommendations. You can specify up to 3 instance types, each at most once.</p>"""
    capacity_reservation_config: NotRequired[
        "capo_sagemaker.types.ai_capacity_reservation_config.AICapacityReservationConfig"
    ]
    """<p>The capacity reservation configuration.</p>"""
    cluster_config: NotRequired[
        "capo_sagemaker.types.ai_recommendation_cluster_config.AIRecommendationClusterConfig"
    ]
    """<p>The SageMaker HyperPod cluster to benchmark candidate deployments on. While the job runs, SageMaker AI creates an instance group in the cluster, adds nodes of the instance type in <code>ComputeAllowance</code> to it, up to <code>MaxNodes</code>, and removes them when the job ends. These nodes are billed as part of your cluster. If <code>OptimizeModel</code> is true, model optimization runs as SageMaker AI optimization jobs in your account, not on the cluster. You can't specify <code>ClusterConfig</code> together with <code>InstanceTypes</code> or <code>CapacityReservationConfig</code>.</p>"""
    resource_limits: NotRequired[
        "capo_sagemaker.types.ai_recommendation_resource_limits.AIRecommendationResourceLimits"
    ]
    """<p>Limits on the resources a recommended deployment may use. The service chooses each candidate's layout within them. Available where numeric performance targets are enabled. Absent means no limit. These limits cap the recommended deployment; on a job with <code>ComputeSpec.ClusterConfig</code>, <code>ClusterConfig.ComputeAllowance</code> caps the job's own use of the cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationComputeSpec) -> dict:
    out: dict = {}
    if "instance_types" in value:
        import capo_sagemaker.types.ai_recommendation_instance_type_list

        out["InstanceTypes"] = (
            capo_sagemaker.types.ai_recommendation_instance_type_list._serialize_aws_json_1_1(
                value["instance_types"]
            )
        )
    if "capacity_reservation_config" in value:
        import capo_sagemaker.types.ai_capacity_reservation_config

        out["CapacityReservationConfig"] = (
            capo_sagemaker.types.ai_capacity_reservation_config._serialize_aws_json_1_1(
                value["capacity_reservation_config"]
            )
        )
    if "cluster_config" in value:
        import capo_sagemaker.types.ai_recommendation_cluster_config

        out["ClusterConfig"] = (
            capo_sagemaker.types.ai_recommendation_cluster_config._serialize_aws_json_1_1(
                value["cluster_config"]
            )
        )
    if "resource_limits" in value:
        import capo_sagemaker.types.ai_recommendation_resource_limits

        out["ResourceLimits"] = (
            capo_sagemaker.types.ai_recommendation_resource_limits._serialize_aws_json_1_1(
                value["resource_limits"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationComputeSpec:
    out: AIRecommendationComputeSpec = {}  # type: ignore[typeddict-item]
    if data.get("InstanceTypes") is not None:
        import capo_sagemaker.types.ai_recommendation_instance_type_list

        out["instance_types"] = (
            capo_sagemaker.types.ai_recommendation_instance_type_list._deserialize_aws_json_1_1(
                data["InstanceTypes"]
            )
        )
    if data.get("CapacityReservationConfig") is not None:
        import capo_sagemaker.types.ai_capacity_reservation_config

        out["capacity_reservation_config"] = (
            capo_sagemaker.types.ai_capacity_reservation_config._deserialize_aws_json_1_1(
                data["CapacityReservationConfig"]
            )
        )
    if data.get("ClusterConfig") is not None:
        import capo_sagemaker.types.ai_recommendation_cluster_config

        out["cluster_config"] = (
            capo_sagemaker.types.ai_recommendation_cluster_config._deserialize_aws_json_1_1(
                data["ClusterConfig"]
            )
        )
    if data.get("ResourceLimits") is not None:
        import capo_sagemaker.types.ai_recommendation_resource_limits

        out["resource_limits"] = (
            capo_sagemaker.types.ai_recommendation_resource_limits._deserialize_aws_json_1_1(
                data["ResourceLimits"]
            )
        )
    return out
