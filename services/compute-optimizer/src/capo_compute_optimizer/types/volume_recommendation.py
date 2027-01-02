"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#VolumeRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.account_id
    import capo_compute_optimizer.types.current_performance_risk
    import capo_compute_optimizer.types.ebs_effective_recommendation_preferences
    import capo_compute_optimizer.types.ebs_finding
    import capo_compute_optimizer.types.ebs_utilization_metrics
    import capo_compute_optimizer.types.last_refresh_timestamp
    import capo_compute_optimizer.types.look_back_period_in_days
    import capo_compute_optimizer.types.tags
    import capo_compute_optimizer.types.volume_arn
    import capo_compute_optimizer.types.volume_configuration
    import capo_compute_optimizer.types.volume_recommendation_options


class VolumeRecommendation(TypedDict, closed=True):
    volume_arn: NotRequired["capo_compute_optimizer.types.volume_arn.VolumeArn"]
    """<p>The Amazon Resource Name (ARN) of the current volume.</p>"""
    account_id: NotRequired["capo_compute_optimizer.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID of the volume.</p>"""
    current_configuration: NotRequired[
        "capo_compute_optimizer.types.volume_configuration.VolumeConfiguration"
    ]
    """<p>An array of objects that describe the current configuration of the volume.</p>"""
    finding: NotRequired["capo_compute_optimizer.types.ebs_finding.EBSFinding"]
    """<p>The finding classification of the volume.</p> <p>Findings for volumes include:</p> <ul> <li> <p> <code>NotOptimized</code> - A volume is considered not optimized when Compute Optimizer identifies a recommendation that can provide better performance or cost for your workload. If the top recommendation for a volume is <code>gp3a</code> or <code>io2a</code>, the finding is <code>NotOptimized</code>.</p> </li> <li> <p> <b> <code>Optimized</code> </b>—An volume is considered optimized when Compute Optimizer determines that the volume is correctly provisioned to run your workload based on the chosen volume type. For optimized resources, Compute Optimizer might recommend a new generation volume type.</p> </li> </ul>"""
    utilization_metrics: NotRequired[
        "capo_compute_optimizer.types.ebs_utilization_metrics.EBSUtilizationMetrics"
    ]
    """<p>An array of objects that describe the utilization metrics of the volume.</p>"""
    look_back_period_in_days: (
        "capo_compute_optimizer.types.look_back_period_in_days.LookBackPeriodInDays"
    )
    """<p>The number of days for which utilization metrics were analyzed for the volume.</p>"""
    volume_recommendation_options: NotRequired[
        "capo_compute_optimizer.types.volume_recommendation_options.VolumeRecommendationOptions"
    ]
    """<p>An array of objects that describe the recommendation options for the volume.</p>"""
    last_refresh_timestamp: NotRequired[
        "capo_compute_optimizer.types.last_refresh_timestamp.LastRefreshTimestamp"
    ]
    """<p>The timestamp of when the volume recommendation was last generated.</p>"""
    current_performance_risk: NotRequired[
        "capo_compute_optimizer.types.current_performance_risk.CurrentPerformanceRisk"
    ]
    """<p>The risk of the current EBS volume not meeting the performance needs of its workloads. The higher the risk, the more likely the current EBS volume doesn't have sufficient capacity.</p>"""
    effective_recommendation_preferences: NotRequired[
        "capo_compute_optimizer.types.ebs_effective_recommendation_preferences.EBSEffectiveRecommendationPreferences"
    ]
    """<p> Describes the effective recommendation preferences for Amazon EBS volume. </p>"""
    tags: NotRequired["capo_compute_optimizer.types.tags.Tags"]
    """<p> A list of tags assigned to your Amazon EBS volume recommendations. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VolumeRecommendation:
    out: VolumeRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("volumeArn") is not None:
        out["volume_arn"] = data["volumeArn"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("currentConfiguration") is not None:
        import capo_compute_optimizer.types.volume_configuration

        out["current_configuration"] = (
            capo_compute_optimizer.types.volume_configuration._deserialize_aws_json_1_0(
                data["currentConfiguration"]
            )
        )
    if data.get("finding") is not None:
        import capo_compute_optimizer.types.ebs_finding

        out["finding"] = (
            capo_compute_optimizer.types.ebs_finding._deserialize_aws_json_1_0(
                data["finding"]
            )
        )
    if data.get("utilizationMetrics") is not None:
        import capo_compute_optimizer.types.ebs_utilization_metrics

        out["utilization_metrics"] = (
            capo_compute_optimizer.types.ebs_utilization_metrics._deserialize_aws_json_1_0(
                data["utilizationMetrics"]
            )
        )
    if data.get("lookBackPeriodInDays") is not None:
        out["look_back_period_in_days"] = float(data["lookBackPeriodInDays"])
    else:
        out["look_back_period_in_days"] = 0
    if data.get("volumeRecommendationOptions") is not None:
        import capo_compute_optimizer.types.volume_recommendation_options

        out["volume_recommendation_options"] = (
            capo_compute_optimizer.types.volume_recommendation_options._deserialize_aws_json_1_0(
                data["volumeRecommendationOptions"]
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
        import capo_compute_optimizer.types.ebs_effective_recommendation_preferences

        out["effective_recommendation_preferences"] = (
            capo_compute_optimizer.types.ebs_effective_recommendation_preferences._deserialize_aws_json_1_0(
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
def _deserialize_cbor(data: dict) -> VolumeRecommendation:
    out: VolumeRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("volumeArn") is not None:
        out["volume_arn"] = data["volumeArn"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("currentConfiguration") is not None:
        import capo_compute_optimizer.types.volume_configuration

        out["current_configuration"] = (
            capo_compute_optimizer.types.volume_configuration._deserialize_cbor(
                data["currentConfiguration"]
            )
        )
    if data.get("finding") is not None:
        import capo_compute_optimizer.types.ebs_finding

        out["finding"] = capo_compute_optimizer.types.ebs_finding._deserialize_cbor(
            data["finding"]
        )
    if data.get("utilizationMetrics") is not None:
        import capo_compute_optimizer.types.ebs_utilization_metrics

        out["utilization_metrics"] = (
            capo_compute_optimizer.types.ebs_utilization_metrics._deserialize_cbor(
                data["utilizationMetrics"]
            )
        )
    if data.get("lookBackPeriodInDays") is not None:
        out["look_back_period_in_days"] = float(data["lookBackPeriodInDays"])
    else:
        out["look_back_period_in_days"] = 0
    if data.get("volumeRecommendationOptions") is not None:
        import capo_compute_optimizer.types.volume_recommendation_options

        out["volume_recommendation_options"] = (
            capo_compute_optimizer.types.volume_recommendation_options._deserialize_cbor(
                data["volumeRecommendationOptions"]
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
        import capo_compute_optimizer.types.ebs_effective_recommendation_preferences

        out["effective_recommendation_preferences"] = (
            capo_compute_optimizer.types.ebs_effective_recommendation_preferences._deserialize_cbor(
                data["effectiveRecommendationPreferences"]
            )
        )
    if data.get("tags") is not None:
        import capo_compute_optimizer.types.tags

        out["tags"] = capo_compute_optimizer.types.tags._deserialize_cbor(data["tags"])
    return out
