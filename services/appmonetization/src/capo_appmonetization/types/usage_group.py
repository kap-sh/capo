"""Generated from Smithy shape ``com.amazonaws.appmonetization#UsageGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.group_key
    import capo_appmonetization.types.metric_name


class UsageGroup(TypedDict, closed=True):
    key: "capo_appmonetization.types.group_key.GroupKey"
    """The value of the groupBy dimension for this row."""
    metric_name: NotRequired["capo_appmonetization.types.metric_name.MetricName"]
    """The name of the metric, when the summary is grouped by metric."""
    usage: "int"
    """The number of usage events in this group."""


# --- restJson1 ser/de ---
def serialize_json(value: UsageGroup) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    if "metric_name" in value:
        out["metricName"] = value["metric_name"]
    out["usage"] = value["usage"]
    return out


def deserialize_json(data: dict) -> UsageGroup:
    out: UsageGroup = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    if data.get("metricName") is not None:
        out["metric_name"] = data["metricName"]
    if data.get("usage") is not None:
        out["usage"] = data["usage"]
    else:
        out["usage"] = 0
    return out
