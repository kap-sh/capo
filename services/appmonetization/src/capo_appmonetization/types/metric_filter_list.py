"""Generated from Smithy shape ``com.amazonaws.appmonetization#MetricFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.metric_filter

MetricFilterList: TypeAlias = list[
    "capo_appmonetization.types.metric_filter.MetricFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetricFilterList) -> list:
    import capo_appmonetization.types.metric_filter

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.metric_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MetricFilterList:
    import capo_appmonetization.types.metric_filter

    out: MetricFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.metric_filter._deserialize_json(item))
    return out
