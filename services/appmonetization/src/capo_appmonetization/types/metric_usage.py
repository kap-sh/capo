"""Generated from Smithy shape ``com.amazonaws.appmonetization#MetricUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.metric_id
    import capo_appmonetization.types.quantity


class MetricUsage(TypedDict, closed=True):
    metric_id: "capo_appmonetization.types.metric_id.MetricId"
    """The metric this usage is for."""
    quantity: "capo_appmonetization.types.quantity.Quantity"
    """The metric's usage over the window, as a plain decimal string (for example, "1500" or "12.5"). For a SUM or COUNT metric this is the total; for a MAX metric it is the largest value recorded. Within a fixed window the value can only grow, as late-arriving events are counted."""


# --- restJson1 ser/de ---
def serialize_json(value: MetricUsage) -> dict:
    out: dict = {}
    out["metricId"] = value["metric_id"]
    out["quantity"] = value["quantity"]
    return out


def deserialize_json(data: dict) -> MetricUsage:
    out: MetricUsage = {}  # type: ignore[typeddict-item]
    if data.get("metricId") is not None:
        out["metric_id"] = data["metricId"]
    else:
        out["metric_id"] = ""
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    else:
        out["quantity"] = ""
    return out
