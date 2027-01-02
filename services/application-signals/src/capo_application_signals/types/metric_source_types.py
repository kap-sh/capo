"""Generated from Smithy shape ``com.amazonaws.applicationsignals#MetricSourceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.metric_source_type

MetricSourceTypes: TypeAlias = list[
    "capo_application_signals.types.metric_source_type.MetricSourceType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetricSourceTypes) -> list:
    import capo_application_signals.types.metric_source_type

    out: list = []
    for item in value:
        out.append(
            capo_application_signals.types.metric_source_type._serialize_json(item)
        )
    return out
