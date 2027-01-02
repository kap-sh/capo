"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#GetRecommendationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.action_type
    import capo_cost_optimization_hub.types.datetime
    import capo_cost_optimization_hub.types.implementation_effort
    import capo_cost_optimization_hub.types.resource_details
    import capo_cost_optimization_hub.types.resource_type
    import capo_cost_optimization_hub.types.source
    import capo_cost_optimization_hub.types.tag_list


class GetRecommendationResponse(TypedDict, closed=True):
    recommendation_id: NotRequired["str"]
    """<p>The ID for the recommendation.</p>"""
    resource_id: NotRequired["str"]
    """<p>The unique identifier for the resource. This is the same as the Amazon Resource Name (ARN), if available.</p>"""
    resource_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    account_id: NotRequired["str"]
    """<p>The account to which the recommendation applies.</p>"""
    currency_code: NotRequired["str"]
    """<p>The currency code used for the recommendation.</p>"""
    recommendation_lookback_period_in_days: NotRequired["int"]
    """<p>The lookback period that's used to generate the recommendation.</p>"""
    cost_calculation_lookback_period_in_days: NotRequired["int"]
    """<p>The lookback period used to calculate cost impact for a recommendation.</p>"""
    estimated_savings_percentage: NotRequired["float"]
    """<p>The estimated savings percentage relative to the total cost over the cost calculation lookback period.</p>"""
    estimated_savings_over_cost_calculation_lookback_period: NotRequired["float"]
    """<p>The estimated savings amount over the lookback period used to calculate cost impact for a recommendation.</p>"""
    current_resource_type: NotRequired[
        "capo_cost_optimization_hub.types.resource_type.ResourceType"
    ]
    """<p>The type of resource.</p>"""
    recommended_resource_type: NotRequired[
        "capo_cost_optimization_hub.types.resource_type.ResourceType"
    ]
    """<p>The resource type of the recommendation.</p>"""
    region: NotRequired["str"]
    """<p>The Amazon Web Services Region of the resource.</p>"""
    source: NotRequired["capo_cost_optimization_hub.types.source.Source"]
    """<p>The source of the recommendation.</p>"""
    last_refresh_timestamp: NotRequired[
        "capo_cost_optimization_hub.types.datetime.Datetime"
    ]
    """<p>The time when the recommendation was last generated.</p>"""
    estimated_monthly_savings: NotRequired["float"]
    """<p>The estimated monthly savings amount for the recommendation.</p>"""
    estimated_monthly_cost: NotRequired["float"]
    """<p>The estimated monthly cost of the current resource. For Reserved Instances and Savings Plans, it refers to the cost for eligible usage.</p>"""
    implementation_effort: NotRequired[
        "capo_cost_optimization_hub.types.implementation_effort.ImplementationEffort"
    ]
    """<p>The effort required to implement the recommendation.</p>"""
    restart_needed: NotRequired["bool"]
    """<p>Whether or not implementing the recommendation requires a restart.</p>"""
    action_type: NotRequired["capo_cost_optimization_hub.types.action_type.ActionType"]
    """<p>The type of action you can take by adopting the recommendation.</p>"""
    rollback_possible: NotRequired["bool"]
    """<p>Whether or not implementing the recommendation can be rolled back.</p>"""
    current_resource_details: NotRequired[
        "capo_cost_optimization_hub.types.resource_details.ResourceDetails"
    ]
    """<p>The details for the resource.</p>"""
    recommended_resource_details: NotRequired[
        "capo_cost_optimization_hub.types.resource_details.ResourceDetails"
    ]
    """<p>The details about the recommended resource.</p>"""
    tags: NotRequired["capo_cost_optimization_hub.types.tag_list.TagList"]
    """<p>A list of tags associated with the resource for which the recommendation exists.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetRecommendationResponse:
    out: GetRecommendationResponse = {}  # type: ignore[typeddict-item]
    if data.get("recommendationId") is not None:
        out["recommendation_id"] = data["recommendationId"]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("recommendationLookbackPeriodInDays") is not None:
        out["recommendation_lookback_period_in_days"] = data[
            "recommendationLookbackPeriodInDays"
        ]
    if data.get("costCalculationLookbackPeriodInDays") is not None:
        out["cost_calculation_lookback_period_in_days"] = data[
            "costCalculationLookbackPeriodInDays"
        ]
    if data.get("estimatedSavingsPercentage") is not None:
        out["estimated_savings_percentage"] = float(data["estimatedSavingsPercentage"])
    if data.get("estimatedSavingsOverCostCalculationLookbackPeriod") is not None:
        out["estimated_savings_over_cost_calculation_lookback_period"] = float(
            data["estimatedSavingsOverCostCalculationLookbackPeriod"]
        )
    if data.get("currentResourceType") is not None:
        import capo_cost_optimization_hub.types.resource_type

        out["current_resource_type"] = (
            capo_cost_optimization_hub.types.resource_type._deserialize_aws_json_1_0(
                data["currentResourceType"]
            )
        )
    if data.get("recommendedResourceType") is not None:
        import capo_cost_optimization_hub.types.resource_type

        out["recommended_resource_type"] = (
            capo_cost_optimization_hub.types.resource_type._deserialize_aws_json_1_0(
                data["recommendedResourceType"]
            )
        )
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("source") is not None:
        import capo_cost_optimization_hub.types.source

        out["source"] = (
            capo_cost_optimization_hub.types.source._deserialize_aws_json_1_0(
                data["source"]
            )
        )
    if data.get("lastRefreshTimestamp") is not None:
        import capo_cost_optimization_hub.types.datetime

        out["last_refresh_timestamp"] = (
            capo_cost_optimization_hub.types.datetime._deserialize_aws_json_1_0(
                data["lastRefreshTimestamp"]
            )
        )
    if data.get("estimatedMonthlySavings") is not None:
        out["estimated_monthly_savings"] = float(data["estimatedMonthlySavings"])
    if data.get("estimatedMonthlyCost") is not None:
        out["estimated_monthly_cost"] = float(data["estimatedMonthlyCost"])
    if data.get("implementationEffort") is not None:
        import capo_cost_optimization_hub.types.implementation_effort

        out["implementation_effort"] = (
            capo_cost_optimization_hub.types.implementation_effort._deserialize_aws_json_1_0(
                data["implementationEffort"]
            )
        )
    if data.get("restartNeeded") is not None:
        out["restart_needed"] = data["restartNeeded"]
    if data.get("actionType") is not None:
        import capo_cost_optimization_hub.types.action_type

        out["action_type"] = (
            capo_cost_optimization_hub.types.action_type._deserialize_aws_json_1_0(
                data["actionType"]
            )
        )
    if data.get("rollbackPossible") is not None:
        out["rollback_possible"] = data["rollbackPossible"]
    if data.get("currentResourceDetails") is not None:
        import capo_cost_optimization_hub.types.resource_details

        out["current_resource_details"] = (
            capo_cost_optimization_hub.types.resource_details._deserialize_aws_json_1_0(
                data["currentResourceDetails"]
            )
        )
    if data.get("recommendedResourceDetails") is not None:
        import capo_cost_optimization_hub.types.resource_details

        out["recommended_resource_details"] = (
            capo_cost_optimization_hub.types.resource_details._deserialize_aws_json_1_0(
                data["recommendedResourceDetails"]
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
