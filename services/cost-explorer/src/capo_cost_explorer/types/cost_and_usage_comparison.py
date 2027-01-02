"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostAndUsageComparison``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.comparison_metrics
    import capo_cost_explorer.types.expression


class CostAndUsageComparison(TypedDict, closed=True):
    cost_and_usage_selector: NotRequired[
        "capo_cost_explorer.types.expression.Expression"
    ]
    metrics: NotRequired[
        "capo_cost_explorer.types.comparison_metrics.ComparisonMetrics"
    ]
    """<p>A mapping of metric names to their comparison values.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CostAndUsageComparison:
    out: CostAndUsageComparison = {}  # type: ignore[typeddict-item]
    if data.get("CostAndUsageSelector") is not None:
        import capo_cost_explorer.types.expression

        out["cost_and_usage_selector"] = (
            capo_cost_explorer.types.expression._deserialize_aws_json_1_1(
                data["CostAndUsageSelector"]
            )
        )
    if data.get("Metrics") is not None:
        import capo_cost_explorer.types.comparison_metrics

        out["metrics"] = (
            capo_cost_explorer.types.comparison_metrics._deserialize_aws_json_1_1(
                data["Metrics"]
            )
        )
    return out
