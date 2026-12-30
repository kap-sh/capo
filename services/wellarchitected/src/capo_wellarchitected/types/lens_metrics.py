"""Generated from Smithy shape ``com.amazonaws.wellarchitected#LensMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_metric

LensMetrics: TypeAlias = list["capo_wellarchitected.types.lens_metric.LensMetric"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> LensMetrics:
    import capo_wellarchitected.types.lens_metric

    out: LensMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.lens_metric.deserialize_json(item))
    return out
