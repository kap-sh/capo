"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#AutoScalingGroupRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.account_id
    import capo_compute_optimizer.types.auto_scaling_group_arn
    import capo_compute_optimizer.types.auto_scaling_group_configuration
    import capo_compute_optimizer.types.auto_scaling_group_name
    import capo_compute_optimizer.types.auto_scaling_group_recommendation_options
    import capo_compute_optimizer.types.current_performance_risk
    import capo_compute_optimizer.types.effective_recommendation_preferences
    import capo_compute_optimizer.types.finding
    import capo_compute_optimizer.types.gpu_info
    import capo_compute_optimizer.types.inferred_workload_types
    import capo_compute_optimizer.types.last_refresh_timestamp
    import capo_compute_optimizer.types.look_back_period_in_days
    import capo_compute_optimizer.types.utilization_metrics


class AutoScalingGroupRecommendation(TypedDict, closed=True):
    account_id: NotRequired["capo_compute_optimizer.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID of the Auto Scaling group.</p>"""
    auto_scaling_group_arn: NotRequired[
        "capo_compute_optimizer.types.auto_scaling_group_arn.AutoScalingGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Auto Scaling group.</p>"""
    auto_scaling_group_name: NotRequired[
        "capo_compute_optimizer.types.auto_scaling_group_name.AutoScalingGroupName"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    finding: NotRequired["capo_compute_optimizer.types.finding.Finding"]
    """<p>The finding classification of the Auto Scaling group.</p> <p>Findings for Auto Scaling groups include:</p> <ul> <li> <p> <b> <code>NotOptimized</code> </b>—An Auto Scaling group is considered not optimized when Compute Optimizer identifies a recommendation that can provide better performance for your workload.</p> </li> <li> <p> <b> <code>Optimized</code> </b>—An Auto Scaling group is considered optimized when Compute Optimizer determines that the group is correctly provisioned to run your workload based on the chosen instance type. For optimized resources, Compute Optimizer might recommend a new generation instance type.</p> </li> </ul>"""
    utilization_metrics: NotRequired[
        "capo_compute_optimizer.types.utilization_metrics.UtilizationMetrics"
    ]
    """<p>An array of objects that describe the utilization metrics of the Auto Scaling group.</p>"""
    look_back_period_in_days: (
        "capo_compute_optimizer.types.look_back_period_in_days.LookBackPeriodInDays"
    )
    """<p>The number of days for which utilization metrics were analyzed for the Auto Scaling group.</p>"""
    current_configuration: NotRequired[
        "capo_compute_optimizer.types.auto_scaling_group_configuration.AutoScalingGroupConfiguration"
    ]
    """<p>An array of objects that describe the current configuration of the Auto Scaling group.</p>"""
    current_instance_gpu_info: NotRequired[
        "capo_compute_optimizer.types.gpu_info.GpuInfo"
    ]
    """<p> Describes the GPU accelerator settings for the current instance type of the Auto Scaling group. </p>"""
    recommendation_options: NotRequired[
        "capo_compute_optimizer.types.auto_scaling_group_recommendation_options.AutoScalingGroupRecommendationOptions"
    ]
    """<p>An array of objects that describe the recommendation options for the Auto Scaling group.</p>"""
    last_refresh_timestamp: NotRequired[
        "capo_compute_optimizer.types.last_refresh_timestamp.LastRefreshTimestamp"
    ]
    """<p>The timestamp of when the Auto Scaling group recommendation was last generated.</p>"""
    current_performance_risk: NotRequired[
        "capo_compute_optimizer.types.current_performance_risk.CurrentPerformanceRisk"
    ]
    """<p>The risk of the current Auto Scaling group not meeting the performance needs of its workloads. The higher the risk, the more likely the current Auto Scaling group configuration has insufficient capacity and cannot meet workload requirements.</p>"""
    effective_recommendation_preferences: NotRequired[
        "capo_compute_optimizer.types.effective_recommendation_preferences.EffectiveRecommendationPreferences"
    ]
    """<p>An object that describes the effective recommendation preferences for the Auto Scaling group.</p>"""
    inferred_workload_types: NotRequired[
        "capo_compute_optimizer.types.inferred_workload_types.InferredWorkloadTypes"
    ]
    """<p>The applications that might be running on the instances in the Auto Scaling group as inferred by Compute Optimizer.</p> <p>Compute Optimizer can infer if one of the following applications might be running on the instances:</p> <ul> <li> <p> <code>AmazonEmr</code> - Infers that Amazon EMR might be running on the instances.</p> </li> <li> <p> <code>ApacheCassandra</code> - Infers that Apache Cassandra might be running on the instances.</p> </li> <li> <p> <code>ApacheHadoop</code> - Infers that Apache Hadoop might be running on the instances.</p> </li> <li> <p> <code>Memcached</code> - Infers that Memcached might be running on the instances.</p> </li> <li> <p> <code>NGINX</code> - Infers that NGINX might be running on the instances.</p> </li> <li> <p> <code>PostgreSql</code> - Infers that PostgreSQL might be running on the instances.</p> </li> <li> <p> <code>Redis</code> - Infers that Redis might be running on the instances.</p> </li> <li> <p> <code>Kafka</code> - Infers that Kafka might be running on the instance.</p> </li> <li> <p> <code>SQLServer</code> - Infers that SQLServer might be running on the instance.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutoScalingGroupRecommendation:
    out: AutoScalingGroupRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("autoScalingGroupArn") is not None:
        out["auto_scaling_group_arn"] = data["autoScalingGroupArn"]
    if data.get("autoScalingGroupName") is not None:
        out["auto_scaling_group_name"] = data["autoScalingGroupName"]
    if data.get("finding") is not None:
        import capo_compute_optimizer.types.finding

        out["finding"] = capo_compute_optimizer.types.finding._deserialize_aws_json_1_0(
            data["finding"]
        )
    if data.get("utilizationMetrics") is not None:
        import capo_compute_optimizer.types.utilization_metrics

        out["utilization_metrics"] = (
            capo_compute_optimizer.types.utilization_metrics._deserialize_aws_json_1_0(
                data["utilizationMetrics"]
            )
        )
    if data.get("lookBackPeriodInDays") is not None:
        out["look_back_period_in_days"] = float(data["lookBackPeriodInDays"])
    else:
        out["look_back_period_in_days"] = 0
    if data.get("currentConfiguration") is not None:
        import capo_compute_optimizer.types.auto_scaling_group_configuration

        out["current_configuration"] = (
            capo_compute_optimizer.types.auto_scaling_group_configuration._deserialize_aws_json_1_0(
                data["currentConfiguration"]
            )
        )
    if data.get("currentInstanceGpuInfo") is not None:
        import capo_compute_optimizer.types.gpu_info

        out["current_instance_gpu_info"] = (
            capo_compute_optimizer.types.gpu_info._deserialize_aws_json_1_0(
                data["currentInstanceGpuInfo"]
            )
        )
    if data.get("recommendationOptions") is not None:
        import capo_compute_optimizer.types.auto_scaling_group_recommendation_options

        out["recommendation_options"] = (
            capo_compute_optimizer.types.auto_scaling_group_recommendation_options._deserialize_aws_json_1_0(
                data["recommendationOptions"]
            )
        )
    if data.get("lastRefreshTimestamp") is not None:
        import capo_compute_optimizer.types.last_refresh_timestamp

        out["last_refresh_timestamp"] = (
            capo_compute_optimizer.types.last_refresh_timestamp._deserialize_aws_json_1_0(
                data["lastRefreshTimestamp"]
            )
        )
    if data.get("currentPerformanceRisk") is not None:
        import capo_compute_optimizer.types.current_performance_risk

        out["current_performance_risk"] = (
            capo_compute_optimizer.types.current_performance_risk._deserialize_aws_json_1_0(
                data["currentPerformanceRisk"]
            )
        )
    if data.get("effectiveRecommendationPreferences") is not None:
        import capo_compute_optimizer.types.effective_recommendation_preferences

        out["effective_recommendation_preferences"] = (
            capo_compute_optimizer.types.effective_recommendation_preferences._deserialize_aws_json_1_0(
                data["effectiveRecommendationPreferences"]
            )
        )
    if data.get("inferredWorkloadTypes") is not None:
        import capo_compute_optimizer.types.inferred_workload_types

        out["inferred_workload_types"] = (
            capo_compute_optimizer.types.inferred_workload_types._deserialize_aws_json_1_0(
                data["inferredWorkloadTypes"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AutoScalingGroupRecommendation:
    out: AutoScalingGroupRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("autoScalingGroupArn") is not None:
        out["auto_scaling_group_arn"] = data["autoScalingGroupArn"]
    if data.get("autoScalingGroupName") is not None:
        out["auto_scaling_group_name"] = data["autoScalingGroupName"]
    if data.get("finding") is not None:
        import capo_compute_optimizer.types.finding

        out["finding"] = capo_compute_optimizer.types.finding._deserialize_cbor(
            data["finding"]
        )
    if data.get("utilizationMetrics") is not None:
        import capo_compute_optimizer.types.utilization_metrics

        out["utilization_metrics"] = (
            capo_compute_optimizer.types.utilization_metrics._deserialize_cbor(
                data["utilizationMetrics"]
            )
        )
    if data.get("lookBackPeriodInDays") is not None:
        out["look_back_period_in_days"] = float(data["lookBackPeriodInDays"])
    else:
        out["look_back_period_in_days"] = 0
    if data.get("currentConfiguration") is not None:
        import capo_compute_optimizer.types.auto_scaling_group_configuration

        out["current_configuration"] = (
            capo_compute_optimizer.types.auto_scaling_group_configuration._deserialize_cbor(
                data["currentConfiguration"]
            )
        )
    if data.get("currentInstanceGpuInfo") is not None:
        import capo_compute_optimizer.types.gpu_info

        out["current_instance_gpu_info"] = (
            capo_compute_optimizer.types.gpu_info._deserialize_cbor(
                data["currentInstanceGpuInfo"]
            )
        )
    if data.get("recommendationOptions") is not None:
        import capo_compute_optimizer.types.auto_scaling_group_recommendation_options

        out["recommendation_options"] = (
            capo_compute_optimizer.types.auto_scaling_group_recommendation_options._deserialize_cbor(
                data["recommendationOptions"]
            )
        )
    if data.get("lastRefreshTimestamp") is not None:
        import capo_compute_optimizer.types.last_refresh_timestamp

        out["last_refresh_timestamp"] = (
            capo_compute_optimizer.types.last_refresh_timestamp._deserialize_cbor(
                data["lastRefreshTimestamp"]
            )
        )
    if data.get("currentPerformanceRisk") is not None:
        import capo_compute_optimizer.types.current_performance_risk

        out["current_performance_risk"] = (
            capo_compute_optimizer.types.current_performance_risk._deserialize_cbor(
                data["currentPerformanceRisk"]
            )
        )
    if data.get("effectiveRecommendationPreferences") is not None:
        import capo_compute_optimizer.types.effective_recommendation_preferences

        out["effective_recommendation_preferences"] = (
            capo_compute_optimizer.types.effective_recommendation_preferences._deserialize_cbor(
                data["effectiveRecommendationPreferences"]
            )
        )
    if data.get("inferredWorkloadTypes") is not None:
        import capo_compute_optimizer.types.inferred_workload_types

        out["inferred_workload_types"] = (
            capo_compute_optimizer.types.inferred_workload_types._deserialize_cbor(
                data["inferredWorkloadTypes"]
            )
        )
    return out
