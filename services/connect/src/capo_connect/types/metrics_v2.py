"""Generated from Smithy shape ``com.amazonaws.connect#MetricsV2``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.metric_v2

MetricsV2: TypeAlias = list["capo_connect.types.metric_v2.MetricV2"]


# --- restJson1 ser/de ---
def _serialize_json(value: MetricsV2) -> list:
    import capo_connect.types.metric_v2

    out: list = []
    for item in value:
        out.append(capo_connect.types.metric_v2._serialize_json(item))
    return out
