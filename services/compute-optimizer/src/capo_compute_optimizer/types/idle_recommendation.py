"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#IdleRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.account_id
    import capo_compute_optimizer.types.idle_finding
    import capo_compute_optimizer.types.idle_finding_description
    import capo_compute_optimizer.types.idle_recommendation_resource_type
    import capo_compute_optimizer.types.idle_savings_opportunity
    import capo_compute_optimizer.types.idle_savings_opportunity_after_discounts
    import capo_compute_optimizer.types.idle_utilization_metrics
    import capo_compute_optimizer.types.last_refresh_timestamp
    import capo_compute_optimizer.types.look_back_period_in_days
    import capo_compute_optimizer.types.resource_arn
    import capo_compute_optimizer.types.resource_id
    import capo_compute_optimizer.types.tags


class IdleRecommendation(TypedDict, closed=True):
    resource_arn: NotRequired["capo_compute_optimizer.types.resource_arn.ResourceArn"]
    """<p>The ARN of the current idle resource.</p>"""
    resource_id: NotRequired["capo_compute_optimizer.types.resource_id.ResourceId"]
    """<p>The unique identifier for the resource.</p>"""
    resource_type: NotRequired[
        "capo_compute_optimizer.types.idle_recommendation_resource_type.IdleRecommendationResourceType"
    ]
    """<p>The type of resource that is idle.</p>"""
    account_id: NotRequired["capo_compute_optimizer.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID of the idle resource.</p>"""
    finding: NotRequired["capo_compute_optimizer.types.idle_finding.IdleFinding"]
    """<p>The finding classification of an idle resource.</p>"""
    finding_description: NotRequired[
        "capo_compute_optimizer.types.idle_finding_description.IdleFindingDescription"
    ]
    """<p>A summary of the findings for the resource.</p>"""
    savings_opportunity: NotRequired[
        "capo_compute_optimizer.types.idle_savings_opportunity.IdleSavingsOpportunity"
    ]
    """<p>The savings opportunity for the idle resource.</p>"""
    savings_opportunity_after_discounts: NotRequired[
        "capo_compute_optimizer.types.idle_savings_opportunity_after_discounts.IdleSavingsOpportunityAfterDiscounts"
    ]
    """<p>The savings opportunity for the idle resource after any applying discounts.</p>"""
    utilization_metrics: NotRequired[
        "capo_compute_optimizer.types.idle_utilization_metrics.IdleUtilizationMetrics"
    ]
    """<p>An array of objects that describe the utilization metrics of the idle resource.</p>"""
    look_back_period_in_days: (
        "capo_compute_optimizer.types.look_back_period_in_days.LookBackPeriodInDays"
    )
    """<p>The number of days the idle resource utilization metrics were analyzed.</p>"""
    last_refresh_timestamp: NotRequired[
        "capo_compute_optimizer.types.last_refresh_timestamp.LastRefreshTimestamp"
    ]
    """<p>The timestamp of when the idle resource recommendation was last generated.</p>"""
    tags: NotRequired["capo_compute_optimizer.types.tags.Tags"]
    """<p>A list of tags assigned to your idle resource recommendations.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> IdleRecommendation:
    out: IdleRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceType") is not None:
        import capo_compute_optimizer.types.idle_recommendation_resource_type

        out["resource_type"] = (
            capo_compute_optimizer.types.idle_recommendation_resource_type._deserialize_aws_json_1_0(
                data["resourceType"]
            )
        )
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("finding") is not None:
        import capo_compute_optimizer.types.idle_finding

        out["finding"] = (
            capo_compute_optimizer.types.idle_finding._deserialize_aws_json_1_0(
                data["finding"]
            )
        )
    if data.get("findingDescription") is not None:
        out["finding_description"] = data["findingDescription"]
    if data.get("savingsOpportunity") is not None:
        import capo_compute_optimizer.types.idle_savings_opportunity

        out["savings_opportunity"] = (
            capo_compute_optimizer.types.idle_savings_opportunity._deserialize_aws_json_1_0(
                data["savingsOpportunity"]
            )
        )
    if data.get("savingsOpportunityAfterDiscounts") is not None:
        import capo_compute_optimizer.types.idle_savings_opportunity_after_discounts

        out["savings_opportunity_after_discounts"] = (
            capo_compute_optimizer.types.idle_savings_opportunity_after_discounts._deserialize_aws_json_1_0(
                data["savingsOpportunityAfterDiscounts"]
            )
        )
    if data.get("utilizationMetrics") is not None:
        import capo_compute_optimizer.types.idle_utilization_metrics

        out["utilization_metrics"] = (
            capo_compute_optimizer.types.idle_utilization_metrics._deserialize_aws_json_1_0(
                data["utilizationMetrics"]
            )
        )
    if data.get("lookBackPeriodInDays") is not None:
        out["look_back_period_in_days"] = float(data["lookBackPeriodInDays"])
    else:
        out["look_back_period_in_days"] = 0
    if data.get("lastRefreshTimestamp") is not None:
        import capo_compute_optimizer.types.last_refresh_timestamp

        out["last_refresh_timestamp"] = (
            capo_compute_optimizer.types.last_refresh_timestamp._deserialize_aws_json_1_0(
                data["lastRefreshTimestamp"]
            )
        )
    if data.get("tags") is not None:
        import capo_compute_optimizer.types.tags

        out["tags"] = capo_compute_optimizer.types.tags._deserialize_aws_json_1_0(
            data["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> IdleRecommendation:
    out: IdleRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceType") is not None:
        import capo_compute_optimizer.types.idle_recommendation_resource_type

        out["resource_type"] = (
            capo_compute_optimizer.types.idle_recommendation_resource_type._deserialize_cbor(
                data["resourceType"]
            )
        )
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("finding") is not None:
        import capo_compute_optimizer.types.idle_finding

        out["finding"] = capo_compute_optimizer.types.idle_finding._deserialize_cbor(
            data["finding"]
        )
    if data.get("findingDescription") is not None:
        out["finding_description"] = data["findingDescription"]
    if data.get("savingsOpportunity") is not None:
        import capo_compute_optimizer.types.idle_savings_opportunity

        out["savings_opportunity"] = (
            capo_compute_optimizer.types.idle_savings_opportunity._deserialize_cbor(
                data["savingsOpportunity"]
            )
        )
    if data.get("savingsOpportunityAfterDiscounts") is not None:
        import capo_compute_optimizer.types.idle_savings_opportunity_after_discounts

        out["savings_opportunity_after_discounts"] = (
            capo_compute_optimizer.types.idle_savings_opportunity_after_discounts._deserialize_cbor(
                data["savingsOpportunityAfterDiscounts"]
            )
        )
    if data.get("utilizationMetrics") is not None:
        import capo_compute_optimizer.types.idle_utilization_metrics

        out["utilization_metrics"] = (
            capo_compute_optimizer.types.idle_utilization_metrics._deserialize_cbor(
                data["utilizationMetrics"]
            )
        )
    if data.get("lookBackPeriodInDays") is not None:
        out["look_back_period_in_days"] = float(data["lookBackPeriodInDays"])
    else:
        out["look_back_period_in_days"] = 0
    if data.get("lastRefreshTimestamp") is not None:
        import capo_compute_optimizer.types.last_refresh_timestamp

        out["last_refresh_timestamp"] = (
            capo_compute_optimizer.types.last_refresh_timestamp._deserialize_cbor(
                data["lastRefreshTimestamp"]
            )
        )
    if data.get("tags") is not None:
        import capo_compute_optimizer.types.tags

        out["tags"] = capo_compute_optimizer.types.tags._deserialize_cbor(data["tags"])
    return out
