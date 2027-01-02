"""Generated from Smithy shape ``com.amazonaws.costexplorer#ComparisonMetricValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class ComparisonMetricValue(TypedDict, closed=True):
    baseline_time_period_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The numeric value for the baseline time period measurement.</p>"""
    comparison_time_period_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The numeric value for the comparison time period measurement.</p>"""
    difference: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The calculated difference between <code>ComparisonTimePeriodAmount</code> and <code>BaselineTimePeriodAmount</code>.</p>"""
    unit: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The unit of measurement applicable to all numeric values in this comparison.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ComparisonMetricValue:
    out: ComparisonMetricValue = {}  # type: ignore[typeddict-item]
    if data.get("BaselineTimePeriodAmount") is not None:
        out["baseline_time_period_amount"] = data["BaselineTimePeriodAmount"]
    if data.get("ComparisonTimePeriodAmount") is not None:
        out["comparison_time_period_amount"] = data["ComparisonTimePeriodAmount"]
    if data.get("Difference") is not None:
        out["difference"] = data["Difference"]
    if data.get("Unit") is not None:
        out["unit"] = data["Unit"]
    return out
