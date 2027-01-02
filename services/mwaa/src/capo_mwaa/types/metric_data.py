"""Generated from Smithy shape ``com.amazonaws.mwaa#MetricData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mwaa.types.metric_datum

MetricData: TypeAlias = list["capo_mwaa.types.metric_datum.MetricDatum"]


# --- restJson1 ser/de ---
def _serialize_json(value: MetricData) -> list:
    import capo_mwaa.types.metric_datum

    out: list = []
    for item in value:
        out.append(capo_mwaa.types.metric_datum._serialize_json(item))
    return out
