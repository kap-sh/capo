"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationDeploymentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_copy_count_per_instance
    import capo_sagemaker.types.ai_recommendation_deployment_s3_channel_list
    import capo_sagemaker.types.ai_recommendation_instance_count
    import capo_sagemaker.types.ai_recommendation_instance_type
    import capo_sagemaker.types.ai_recommendation_min_cpu_memory_required_in_mb
    import capo_sagemaker.types.ai_recommendation_routing_config
    import capo_sagemaker.types.environment_map
    import capo_sagemaker.types.string


class AIRecommendationDeploymentConfiguration(TypedDict, closed=True):
    s3: NotRequired[
        "capo_sagemaker.types.ai_recommendation_deployment_s3_channel_list.AIRecommendationDeploymentS3ChannelList"
    ]
    """<p>The Amazon S3 data channels for the deployment.</p>"""
    image_uri: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The URI of the container image for the deployment.</p>"""
    instance_type: NotRequired[
        "capo_sagemaker.types.ai_recommendation_instance_type.AIRecommendationInstanceType"
    ]
    """<p>The recommended instance type for the deployment.</p>"""
    instance_count: NotRequired[
        "capo_sagemaker.types.ai_recommendation_instance_count.AIRecommendationInstanceCount"
    ]
    """<p>The recommended number of instances for the deployment.</p>"""
    copy_count_per_instance: NotRequired[
        "capo_sagemaker.types.ai_recommendation_copy_count_per_instance.AIRecommendationCopyCountPerInstance"
    ]
    """<p>The number of model copies per instance.</p>"""
    environment_variables: NotRequired[
        "capo_sagemaker.types.environment_map.EnvironmentMap"
    ]
    """<p>The environment variables for the deployment.</p>"""
    min_cpu_memory_required_in_mb: NotRequired[
        "capo_sagemaker.types.ai_recommendation_min_cpu_memory_required_in_mb.AIRecommendationMinCpuMemoryRequiredInMb"
    ]
    """<p>The minimum host (CPU) memory, in MiB, to reserve for each model copy when deploying the recommendation as an Inference Component. This value maps to the Inference Component's <code>ComputeResourceRequirements$MinMemoryRequiredInMb</code> field.</p>"""
    routing_config: NotRequired[
        "capo_sagemaker.types.ai_recommendation_routing_config.AIRecommendationRoutingConfig"
    ]
    """<p>How to route requests across the deployment's model copies. On a SageMaker AI endpoint, set it as the production variant's <code>RoutingConfig</code> when you create the endpoint configuration. The service recommends <code>LEAST_OUTSTANDING_REQUESTS</code>. <code>ExpectedPerformance</code> is measured on one model copy, and least-outstanding-requests routing keeps the load on each copy even, so each copy runs at about the load measured. With random routing, SageMaker AI's default, some copies get more requests than others, and a deployment of several copies can have a tail latency many times the measured one. Absent on recommendations from jobs that finished before the service returned it.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationDeploymentConfiguration:
    out: AIRecommendationDeploymentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3") is not None:
        import capo_sagemaker.types.ai_recommendation_deployment_s3_channel_list

        out["s3"] = (
            capo_sagemaker.types.ai_recommendation_deployment_s3_channel_list._deserialize_aws_json_1_1(
                data["S3"]
            )
        )
    if data.get("ImageUri") is not None:
        out["image_uri"] = data["ImageUri"]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.ai_recommendation_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.ai_recommendation_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("InstanceCount") is not None:
        out["instance_count"] = data["InstanceCount"]
    if data.get("CopyCountPerInstance") is not None:
        out["copy_count_per_instance"] = data["CopyCountPerInstance"]
    if data.get("EnvironmentVariables") is not None:
        import capo_sagemaker.types.environment_map

        out["environment_variables"] = (
            capo_sagemaker.types.environment_map._deserialize_aws_json_1_1(
                data["EnvironmentVariables"]
            )
        )
    if data.get("MinCpuMemoryRequiredInMb") is not None:
        out["min_cpu_memory_required_in_mb"] = data["MinCpuMemoryRequiredInMb"]
    if data.get("RoutingConfig") is not None:
        import capo_sagemaker.types.ai_recommendation_routing_config

        out["routing_config"] = (
            capo_sagemaker.types.ai_recommendation_routing_config._deserialize_aws_json_1_1(
                data["RoutingConfig"]
            )
        )
    return out
