"""Generated from Smithy shape ``com.amazonaws.rum#MetricDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rum.types.metric_definition

MetricDefinitions: TypeAlias = list["capo_rum.types.metric_definition.MetricDefinition"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricDefinitions:
    import capo_rum.types.metric_definition

    out: MetricDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rum.types.metric_definition._deserialize_json(item))
    return out
