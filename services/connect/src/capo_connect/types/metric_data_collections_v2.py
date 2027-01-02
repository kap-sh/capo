"""Generated from Smithy shape ``com.amazonaws.connect#MetricDataCollectionsV2``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.metric_data_v2

MetricDataCollectionsV2: TypeAlias = list[
    "capo_connect.types.metric_data_v2.MetricDataV2"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricDataCollectionsV2:
    import capo_connect.types.metric_data_v2

    out: MetricDataCollectionsV2 = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.metric_data_v2._deserialize_json(item))
    return out
