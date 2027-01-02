"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetCostComparisonDriversResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_comparison_drivers
    import capo_cost_explorer.types.next_page_token


class GetCostComparisonDriversResponse(TypedDict, closed=True):
    cost_comparison_drivers: NotRequired[
        "capo_cost_explorer.types.cost_comparison_drivers.CostComparisonDrivers"
    ]
    """<p>An array of comparison results showing factors that drive significant cost differences between <code>BaselineTimePeriod</code> and <code>ComparisonTimePeriod</code>.</p>"""
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The token to retrieve the next set of paginated results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCostComparisonDriversResponse:
    out: GetCostComparisonDriversResponse = {}  # type: ignore[typeddict-item]
    if data.get("CostComparisonDrivers") is not None:
        import capo_cost_explorer.types.cost_comparison_drivers

        out["cost_comparison_drivers"] = (
            capo_cost_explorer.types.cost_comparison_drivers._deserialize_aws_json_1_1(
                data["CostComparisonDrivers"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
