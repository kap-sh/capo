"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#MetricsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.shared_audience_metrics

MetricsList: TypeAlias = list[
    "capo_cleanroomsml.types.shared_audience_metrics.SharedAudienceMetrics"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetricsList) -> list:
    import capo_cleanroomsml.types.shared_audience_metrics

    out: list = []
    for item in value:
        out.append(
            capo_cleanroomsml.types.shared_audience_metrics._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> MetricsList:
    import capo_cleanroomsml.types.shared_audience_metrics

    out: MetricsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.shared_audience_metrics._deserialize_json(item)
        )
    return out
