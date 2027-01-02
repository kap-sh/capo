"""Generated from Smithy shape ``com.amazonaws.wellarchitected#PillarMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.pillar_metric

PillarMetrics: TypeAlias = list["capo_wellarchitected.types.pillar_metric.PillarMetric"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PillarMetrics:
    import capo_wellarchitected.types.pillar_metric

    out: PillarMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.pillar_metric._deserialize_json(item))
    return out
