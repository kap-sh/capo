"""Generated from Smithy shape ``com.amazonaws.costexplorer#MetricValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.metric_amount
    import capo_cost_explorer.types.metric_unit


class MetricValue(TypedDict, closed=True):
    amount: NotRequired["capo_cost_explorer.types.metric_amount.MetricAmount"]
    """<p>The actual number that represents the metric.</p>"""
    unit: NotRequired["capo_cost_explorer.types.metric_unit.MetricUnit"]
    """<p>The unit that the metric is given in.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetricValue:
    out: MetricValue = {}  # type: ignore[typeddict-item]
    if data.get("Amount") is not None:
        out["amount"] = data["Amount"]
    if data.get("Unit") is not None:
        out["unit"] = data["Unit"]
    return out
