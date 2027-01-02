"""Generated from Smithy shape ``com.amazonaws.iot#MetricDatumList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.metric_datum

MetricDatumList: TypeAlias = list["capo_iot.types.metric_datum.MetricDatum"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricDatumList:
    import capo_iot.types.metric_datum

    out: MetricDatumList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.metric_datum._deserialize_json(item))
    return out
