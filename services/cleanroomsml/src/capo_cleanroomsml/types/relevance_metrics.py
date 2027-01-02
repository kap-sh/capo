"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#RelevanceMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.relevance_metric

RelevanceMetrics: TypeAlias = list[
    "capo_cleanroomsml.types.relevance_metric.RelevanceMetric"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RelevanceMetrics:
    import capo_cleanroomsml.types.relevance_metric

    out: RelevanceMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanroomsml.types.relevance_metric._deserialize_json(item))
    return out
