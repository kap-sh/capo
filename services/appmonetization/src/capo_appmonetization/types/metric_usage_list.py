"""Generated from Smithy shape ``com.amazonaws.appmonetization#MetricUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.metric_usage

MetricUsageList: TypeAlias = list["capo_appmonetization.types.metric_usage.MetricUsage"]


# --- restJson1 ser/de ---
def serialize_json(value: MetricUsageList) -> list:
    import capo_appmonetization.types.metric_usage

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.metric_usage.serialize_json(item))
    return out


def deserialize_json(data: list) -> MetricUsageList:
    import capo_appmonetization.types.metric_usage

    out: MetricUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.metric_usage.deserialize_json(item))
    return out
