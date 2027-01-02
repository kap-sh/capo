"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostComparisonDriver``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.comparison_metrics
    import capo_cost_explorer.types.cost_drivers
    import capo_cost_explorer.types.expression


class CostComparisonDriver(TypedDict, closed=True):
    cost_selector: NotRequired["capo_cost_explorer.types.expression.Expression"]
    metrics: NotRequired[
        "capo_cost_explorer.types.comparison_metrics.ComparisonMetrics"
    ]
    """<p>A mapping of metric names to their comparison values.</p>"""
    cost_drivers: NotRequired["capo_cost_explorer.types.cost_drivers.CostDrivers"]
    """<p>An array of cost drivers, each representing a cost difference between the baseline and comparison time periods. Each entry also includes a metric delta (for example, usage change) that contributed to the cost variance, along with the identifier and type of change.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CostComparisonDriver:
    out: CostComparisonDriver = {}  # type: ignore[typeddict-item]
    if data.get("CostSelector") is not None:
        import capo_cost_explorer.types.expression

        out["cost_selector"] = (
            capo_cost_explorer.types.expression._deserialize_aws_json_1_1(
                data["CostSelector"]
            )
        )
    if data.get("Metrics") is not None:
        import capo_cost_explorer.types.comparison_metrics

        out["metrics"] = (
            capo_cost_explorer.types.comparison_metrics._deserialize_aws_json_1_1(
                data["Metrics"]
            )
        )
    if data.get("CostDrivers") is not None:
        import capo_cost_explorer.types.cost_drivers

        out["cost_drivers"] = (
            capo_cost_explorer.types.cost_drivers._deserialize_aws_json_1_1(
                data["CostDrivers"]
            )
        )
    return out
