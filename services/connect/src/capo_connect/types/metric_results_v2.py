"""Generated from Smithy shape ``com.amazonaws.connect#MetricResultsV2``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.metric_result_v2

MetricResultsV2: TypeAlias = list["capo_connect.types.metric_result_v2.MetricResultV2"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricResultsV2:
    import capo_connect.types.metric_result_v2

    out: MetricResultsV2 = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.metric_result_v2._deserialize_json(item))
    return out
