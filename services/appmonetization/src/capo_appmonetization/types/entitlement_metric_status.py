"""Generated from Smithy shape ``com.amazonaws.appmonetization#EntitlementMetricStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.metric_id


class EntitlementMetricStatus(TypedDict, closed=True):
    metric_id: "capo_appmonetization.types.metric_id.MetricId"
    """The ID of the metric."""
    used_quantity: "int"
    """The quantity of the metric already used in the current period."""
    included_quantity: "int"
    """The quantity included for the period, prorated after a mid-period plan change. Only metrics with a limit are listed."""
    remaining_quantity: "int"
    """max(0, includedQuantity - usedQuantity)."""


# --- restJson1 ser/de ---
def serialize_json(value: EntitlementMetricStatus) -> dict:
    out: dict = {}
    out["metricId"] = value["metric_id"]
    out["usedQuantity"] = value["used_quantity"]
    out["includedQuantity"] = value["included_quantity"]
    out["remainingQuantity"] = value["remaining_quantity"]
    return out


def deserialize_json(data: dict) -> EntitlementMetricStatus:
    out: EntitlementMetricStatus = {}  # type: ignore[typeddict-item]
    if data.get("metricId") is not None:
        out["metric_id"] = data["metricId"]
    else:
        out["metric_id"] = ""
    if data.get("usedQuantity") is not None:
        out["used_quantity"] = data["usedQuantity"]
    else:
        out["used_quantity"] = 0
    if data.get("includedQuantity") is not None:
        out["included_quantity"] = data["includedQuantity"]
    else:
        out["included_quantity"] = 0
    if data.get("remainingQuantity") is not None:
        out["remaining_quantity"] = data["remainingQuantity"]
    else:
        out["remaining_quantity"] = 0
    return out
