"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSServiceRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.account_id
    import capo_compute_optimizer.types.current_performance_risk
    import capo_compute_optimizer.types.ecs_effective_recommendation_preferences
    import capo_compute_optimizer.types.ecs_service_launch_type
    import capo_compute_optimizer.types.ecs_service_recommendation_finding
    import capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_codes
    import capo_compute_optimizer.types.ecs_service_recommendation_options
    import capo_compute_optimizer.types.ecs_service_utilization_metrics
    import capo_compute_optimizer.types.last_refresh_timestamp
    import capo_compute_optimizer.types.look_back_period_in_days
    import capo_compute_optimizer.types.service_arn
    import capo_compute_optimizer.types.service_configuration
    import capo_compute_optimizer.types.tags


class ECSServiceRecommendation(TypedDict, closed=True):
    service_arn: NotRequired["capo_compute_optimizer.types.service_arn.ServiceArn"]
    """<p> The Amazon Resource Name (ARN) of the current Amazon ECS service. </p> <p> The following is the format of the ARN: </p> <p> <code>arn:aws:ecs:region:aws_account_id:service/cluster-name/service-name</code> </p>"""
    account_id: NotRequired["capo_compute_optimizer.types.account_id.AccountId"]
    """<p> The Amazon Web Services account ID of the Amazon ECS service. </p>"""
    current_service_configuration: NotRequired[
        "capo_compute_optimizer.types.service_configuration.ServiceConfiguration"
    ]
    """<p> The configuration of the current Amazon ECS service. </p>"""
    utilization_metrics: NotRequired[
        "capo_compute_optimizer.types.ecs_service_utilization_metrics.ECSServiceUtilizationMetrics"
    ]
    """<p> An array of objects that describe the utilization metrics of the Amazon ECS service. </p>"""
    lookback_period_in_days: (
        "capo_compute_optimizer.types.look_back_period_in_days.LookBackPeriodInDays"
    )
    """<p> The number of days the Amazon ECS service utilization metrics were analyzed. </p>"""
    launch_type: NotRequired[
        "capo_compute_optimizer.types.ecs_service_launch_type.ECSServiceLaunchType"
    ]
    """<p> The launch type the Amazon ECS service is using. </p> <note> <p>Compute Optimizer only supports the Fargate launch type.</p> </note>"""
    last_refresh_timestamp: NotRequired[
        "capo_compute_optimizer.types.last_refresh_timestamp.LastRefreshTimestamp"
    ]
    """<p> The timestamp of when the Amazon ECS service recommendation was last generated. </p>"""
    finding: NotRequired[
        "capo_compute_optimizer.types.ecs_service_recommendation_finding.ECSServiceRecommendationFinding"
    ]
    """<p> The finding classification of an Amazon ECS service. </p> <p>Findings for Amazon ECS services include:</p> <ul> <li> <p> <b> <code>Underprovisioned</code> </b> — When Compute Optimizer detects that there’s not enough memory or CPU, an Amazon ECS service is considered under-provisioned. An under-provisioned service might result in poor application performance.</p> </li> <li> <p> <b> <code>Overprovisioned</code> </b> — When Compute Optimizer detects that there’s excessive memory or CPU, an Amazon ECS service is considered over-provisioned. An over-provisioned service might result in additional infrastructure costs. </p> </li> <li> <p> <b> <code>Optimized</code> </b> — When both the CPU and memory of your Amazon ECS service meet the performance requirements of your workload, the service is considered optimized.</p> </li> </ul>"""
    finding_reason_codes: NotRequired[
        "capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_codes.ECSServiceRecommendationFindingReasonCodes"
    ]
    """<p> The reason for the finding classification of an Amazon ECS service. </p> <p>Finding reason codes for Amazon ECS services include:</p> <ul> <li> <p> <b> <code>CPUUnderprovisioned</code> </b> — The service CPU configuration can be sized up to enhance the performance of your workload. This is identified by analyzing the <code>CPUUtilization</code> metric of the current service during the look-back period.</p> </li> <li> <p> <b> <code>CPUOverprovisioned</code> </b> — The service CPU configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the <code>CPUUtilization</code> metric of the current service during the look-back period. </p> </li> <li> <p> <b> <code>MemoryUnderprovisioned</code> </b> — The service memory configuration can be sized up to enhance the performance of your workload. This is identified by analyzing the <code>MemoryUtilization</code> metric of the current service during the look-back period.</p> </li> <li> <p> <b> <code>MemoryOverprovisioned</code> </b> — The service memory configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the <code>MemoryUtilization</code> metric of the current service during the look-back period.</p> </li> </ul>"""
    service_recommendation_options: NotRequired[
        "capo_compute_optimizer.types.ecs_service_recommendation_options.ECSServiceRecommendationOptions"
    ]
    """<p> An array of objects that describe the recommendation options for the Amazon ECS service. </p>"""
    current_performance_risk: NotRequired[
        "capo_compute_optimizer.types.current_performance_risk.CurrentPerformanceRisk"
    ]
    """<p> The risk of the current Amazon ECS service not meeting the performance needs of its workloads. The higher the risk, the more likely the current service can't meet the performance requirements of its workload. </p>"""
    effective_recommendation_preferences: NotRequired[
        "capo_compute_optimizer.types.ecs_effective_recommendation_preferences.ECSEffectiveRecommendationPreferences"
    ]
    """<p> Describes the effective recommendation preferences for Amazon ECS services. </p>"""
    tags: NotRequired["capo_compute_optimizer.types.tags.Tags"]
    """<p> A list of tags assigned to your Amazon ECS service recommendations. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ECSServiceRecommendation:
    out: ECSServiceRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("currentServiceConfiguration") is not None:
        import capo_compute_optimizer.types.service_configuration

        out["current_service_configuration"] = (
            capo_compute_optimizer.types.service_configuration._deserialize_aws_json_1_0(
                data["currentServiceConfiguration"]
            )
        )
    if data.get("utilizationMetrics") is not None:
        import capo_compute_optimizer.types.ecs_service_utilization_metrics

        out["utilization_metrics"] = (
            capo_compute_optimizer.types.ecs_service_utilization_metrics._deserialize_aws_json_1_0(
                data["utilizationMetrics"]
            )
        )
    if data.get("lookbackPeriodInDays") is not None:
        out["lookback_period_in_days"] = float(data["lookbackPeriodInDays"])
    else:
        out["lookback_period_in_days"] = 0
    if data.get("launchType") is not None:
        import capo_compute_optimizer.types.ecs_service_launch_type

        out["launch_type"] = (
            capo_compute_optimizer.types.ecs_service_launch_type._deserialize_aws_json_1_0(
                data["launchType"]
            )
        )
    if data.get("lastRefreshTimestamp") is not None:
        import capo_compute_optimizer.types.last_refresh_timestamp

        out["last_refresh_timestamp"] = (
            capo_compute_optimizer.types.last_refresh_timestamp._deserialize_aws_json_1_0(
                data["lastRefreshTimestamp"]
            )
        )
    if data.get("finding") is not None:
        import capo_compute_optimizer.types.ecs_service_recommendation_finding

        out["finding"] = (
            capo_compute_optimizer.types.ecs_service_recommendation_finding._deserialize_aws_json_1_0(
                data["finding"]
            )
        )
    if data.get("findingReasonCodes") is not None:
        import capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_codes

        out["finding_reason_codes"] = (
            capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_codes._deserialize_aws_json_1_0(
                data["findingReasonCodes"]
            )
        )
    if data.get("serviceRecommendationOptions") is not None:
        import capo_compute_optimizer.types.ecs_service_recommendation_options

        out["service_recommendation_options"] = (
            capo_compute_optimizer.types.ecs_service_recommendation_options._deserialize_aws_json_1_0(
                data["serviceRecommendationOptions"]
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
        import capo_compute_optimizer.types.ecs_effective_recommendation_preferences

        out["effective_recommendation_preferences"] = (
            capo_compute_optimizer.types.ecs_effective_recommendation_preferences._deserialize_aws_json_1_0(
                data["effectiveRecommendationPreferences"]
            )
        )
    if data.get("tags") is not None:
        import capo_compute_optimizer.types.tags

        out["tags"] = capo_compute_optimizer.types.tags._deserialize_aws_json_1_0(
            data["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ECSServiceRecommendation:
    out: ECSServiceRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("currentServiceConfiguration") is not None:
        import capo_compute_optimizer.types.service_configuration

        out["current_service_configuration"] = (
            capo_compute_optimizer.types.service_configuration._deserialize_cbor(
                data["currentServiceConfiguration"]
            )
        )
    if data.get("utilizationMetrics") is not None:
        import capo_compute_optimizer.types.ecs_service_utilization_metrics

        out["utilization_metrics"] = (
            capo_compute_optimizer.types.ecs_service_utilization_metrics._deserialize_cbor(
                data["utilizationMetrics"]
            )
        )
    if data.get("lookbackPeriodInDays") is not None:
        out["lookback_period_in_days"] = float(data["lookbackPeriodInDays"])
    else:
        out["lookback_period_in_days"] = 0
    if data.get("launchType") is not None:
        import capo_compute_optimizer.types.ecs_service_launch_type

        out["launch_type"] = (
            capo_compute_optimizer.types.ecs_service_launch_type._deserialize_cbor(
                data["launchType"]
            )
        )
    if data.get("lastRefreshTimestamp") is not None:
        import capo_compute_optimizer.types.last_refresh_timestamp

        out["last_refresh_timestamp"] = (
            capo_compute_optimizer.types.last_refresh_timestamp._deserialize_cbor(
                data["lastRefreshTimestamp"]
            )
        )
    if data.get("finding") is not None:
        import capo_compute_optimizer.types.ecs_service_recommendation_finding

        out["finding"] = (
            capo_compute_optimizer.types.ecs_service_recommendation_finding._deserialize_cbor(
                data["finding"]
            )
        )
    if data.get("findingReasonCodes") is not None:
        import capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_codes

        out["finding_reason_codes"] = (
            capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_codes._deserialize_cbor(
                data["findingReasonCodes"]
            )
        )
    if data.get("serviceRecommendationOptions") is not None:
        import capo_compute_optimizer.types.ecs_service_recommendation_options

        out["service_recommendation_options"] = (
            capo_compute_optimizer.types.ecs_service_recommendation_options._deserialize_cbor(
                data["serviceRecommendationOptions"]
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
        import capo_compute_optimizer.types.ecs_effective_recommendation_preferences

        out["effective_recommendation_preferences"] = (
            capo_compute_optimizer.types.ecs_effective_recommendation_preferences._deserialize_cbor(
                data["effectiveRecommendationPreferences"]
            )
        )
    if data.get("tags") is not None:
        import capo_compute_optimizer.types.tags

        out["tags"] = capo_compute_optimizer.types.tags._deserialize_cbor(data["tags"])
    return out
