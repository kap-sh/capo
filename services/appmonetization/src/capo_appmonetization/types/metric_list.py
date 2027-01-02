"""Generated from Smithy shape ``com.amazonaws.appmonetization#MetricList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.metric

MetricList: TypeAlias = list["capo_appmonetization.types.metric.Metric"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricList:
    import capo_appmonetization.types.metric

    out: MetricList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.metric._deserialize_json(item))
    return out
