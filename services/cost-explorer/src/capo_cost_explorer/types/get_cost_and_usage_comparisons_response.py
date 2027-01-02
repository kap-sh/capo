"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetCostAndUsageComparisonsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.comparison_metrics
    import capo_cost_explorer.types.cost_and_usage_comparisons
    import capo_cost_explorer.types.next_page_token


class GetCostAndUsageComparisonsResponse(TypedDict, closed=True):
    cost_and_usage_comparisons: NotRequired[
        "capo_cost_explorer.types.cost_and_usage_comparisons.CostAndUsageComparisons"
    ]
    """<p>An array of comparison results showing cost and usage metrics between <code>BaselineTimePeriod</code> and <code>ComparisonTimePeriod</code>.</p>"""
    total_cost_and_usage: NotRequired[
        "capo_cost_explorer.types.comparison_metrics.ComparisonMetrics"
    ]
    """<p>A summary of the total cost and usage, comparing amounts between <code>BaselineTimePeriod</code> and <code>ComparisonTimePeriod</code> and their differences. This total represents the aggregate total across all paginated results, if the response spans multiple pages.</p>"""
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The token to retrieve the next set of paginated results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCostAndUsageComparisonsResponse:
    out: GetCostAndUsageComparisonsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CostAndUsageComparisons") is not None:
        import capo_cost_explorer.types.cost_and_usage_comparisons

        out["cost_and_usage_comparisons"] = (
            capo_cost_explorer.types.cost_and_usage_comparisons._deserialize_aws_json_1_1(
                data["CostAndUsageComparisons"]
            )
        )
    if data.get("TotalCostAndUsage") is not None:
        import capo_cost_explorer.types.comparison_metrics

        out["total_cost_and_usage"] = (
            capo_cost_explorer.types.comparison_metrics._deserialize_aws_json_1_1(
                data["TotalCostAndUsage"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
