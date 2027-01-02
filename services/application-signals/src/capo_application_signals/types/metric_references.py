"""Generated from Smithy shape ``com.amazonaws.applicationsignals#MetricReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.metric_reference

MetricReferences: TypeAlias = list[
    "capo_application_signals.types.metric_reference.MetricReference"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricReferences:
    import capo_application_signals.types.metric_reference

    out: MetricReferences = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.metric_reference._deserialize_json(item)
        )
    return out
