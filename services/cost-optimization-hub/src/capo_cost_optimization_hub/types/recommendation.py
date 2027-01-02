"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#Recommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.datetime
    import capo_cost_optimization_hub.types.source
    import capo_cost_optimization_hub.types.tag_list


class Recommendation(TypedDict, closed=True):
    recommendation_id: NotRequired["str"]
    """<p>The ID for the recommendation.</p>"""
    account_id: NotRequired["str"]
    """<p>The account to which the recommendation applies.</p>"""
    region: NotRequired["str"]
    """<p>The Amazon Web Services Region of the resource.</p>"""
    resource_id: NotRequired["str"]
    """<p>The resource ID for the recommendation.</p>"""
    resource_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) for the recommendation.</p>"""
    current_resource_type: NotRequired["str"]
    """<p>The current resource type.</p>"""
    recommended_resource_type: NotRequired["str"]
    """<p>The recommended resource type.</p>"""
    estimated_monthly_savings: NotRequired["float"]
    """<p>The estimated monthly savings amount for the recommendation.</p>"""
    estimated_savings_percentage: NotRequired["float"]
    """<p>The estimated savings percentage relative to the total cost over the cost calculation lookback period.</p>"""
    estimated_monthly_cost: NotRequired["float"]
    """<p>The estimated monthly cost of the current resource. For Reserved Instances and Savings Plans, it refers to the cost for eligible usage.</p>"""
    currency_code: NotRequired["str"]
    """<p>The currency code used for the recommendation.</p>"""
    implementation_effort: NotRequired["str"]
    """<p>The effort required to implement the recommendation.</p>"""
    restart_needed: NotRequired["bool"]
    """<p>Whether or not implementing the recommendation requires a restart.</p>"""
    action_type: NotRequired["str"]
    """<p>The type of tasks that can be carried out by this action.</p>"""
    rollback_possible: NotRequired["bool"]
    """<p>Whether or not implementing the recommendation can be rolled back.</p>"""
    current_resource_summary: NotRequired["str"]
    """<p>Describes the current resource.</p>"""
    recommended_resource_summary: NotRequired["str"]
    """<p>Describes the recommended resource.</p>"""
    last_refresh_timestamp: NotRequired[
        "capo_cost_optimization_hub.types.datetime.Datetime"
    ]
    """<p>The time when the recommendation was last generated.</p>"""
    recommendation_lookback_period_in_days: NotRequired["int"]
    """<p>The lookback period that's used to generate the recommendation.</p>"""
    source: NotRequired["capo_cost_optimization_hub.types.source.Source"]
    """<p>The source of the recommendation.</p>"""
    tags: NotRequired["capo_cost_optimization_hub.types.tag_list.TagList"]
    """<p>A list of tags assigned to the recommendation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Recommendation:
    out: Recommendation = {}  # type: ignore[typeddict-item]
    if data.get("recommendationId") is not None:
        out["recommendation_id"] = data["recommendationId"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("currentResourceType") is not None:
        out["current_resource_type"] = data["currentResourceType"]
    if data.get("recommendedResourceType") is not None:
        out["recommended_resource_type"] = data["recommendedResourceType"]
    if data.get("estimatedMonthlySavings") is not None:
        out["estimated_monthly_savings"] = float(data["estimatedMonthlySavings"])
    if data.get("estimatedSavingsPercentage") is not None:
        out["estimated_savings_percentage"] = float(data["estimatedSavingsPercentage"])
    if data.get("estimatedMonthlyCost") is not None:
        out["estimated_monthly_cost"] = float(data["estimatedMonthlyCost"])
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("implementationEffort") is not None:
        out["implementation_effort"] = data["implementationEffort"]
    if data.get("restartNeeded") is not None:
        out["restart_needed"] = data["restartNeeded"]
    if data.get("actionType") is not None:
        out["action_type"] = data["actionType"]
    if data.get("rollbackPossible") is not None:
        out["rollback_possible"] = data["rollbackPossible"]
    if data.get("currentResourceSummary") is not None:
        out["current_resource_summary"] = data["currentResourceSummary"]
    if data.get("recommendedResourceSummary") is not None:
        out["recommended_resource_summary"] = data["recommendedResourceSummary"]
    if data.get("lastRefreshTimestamp") is not None:
        import capo_cost_optimization_hub.types.datetime

        out["last_refresh_timestamp"] = (
            capo_cost_optimization_hub.types.datetime._deserialize_aws_json_1_0(
                data["lastRefreshTimestamp"]
            )
        )
    if data.get("recommendationLookbackPeriodInDays") is not None:
        out["recommendation_lookback_period_in_days"] = data[
            "recommendationLookbackPeriodInDays"
        ]
    if data.get("source") is not None:
        import capo_cost_optimization_hub.types.source

        out["source"] = (
            capo_cost_optimization_hub.types.source._deserialize_aws_json_1_0(
                data["source"]
            )
        )
    if data.get("tags") is not None:
        import capo_cost_optimization_hub.types.tag_list

        out["tags"] = (
            capo_cost_optimization_hub.types.tag_list._deserialize_aws_json_1_0(
                data["tags"]
            )
        )
    return out
