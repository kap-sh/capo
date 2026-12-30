"""Generated from Smithy shape ``com.amazonaws.connect#CurrentMetricResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.current_metric_result

CurrentMetricResults: TypeAlias = list[
    "capo_connect.types.current_metric_result.CurrentMetricResult"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CurrentMetricResults:
    import capo_connect.types.current_metric_result

    out: CurrentMetricResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.current_metric_result.deserialize_json(item))
    return out
