"""Generated from Smithy shape ``com.amazonaws.connect#CurrentMetricDataCollections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.current_metric_data

CurrentMetricDataCollections: TypeAlias = list[
    "capo_connect.types.current_metric_data.CurrentMetricData"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CurrentMetricDataCollections:
    import capo_connect.types.current_metric_data

    out: CurrentMetricDataCollections = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.current_metric_data._deserialize_json(item))
    return out
