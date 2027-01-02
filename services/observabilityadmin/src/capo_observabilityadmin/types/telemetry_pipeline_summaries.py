"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#TelemetryPipelineSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.telemetry_pipeline_summary

TelemetryPipelineSummaries: TypeAlias = list[
    "capo_observabilityadmin.types.telemetry_pipeline_summary.TelemetryPipelineSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TelemetryPipelineSummaries:
    import capo_observabilityadmin.types.telemetry_pipeline_summary

    out: TelemetryPipelineSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.telemetry_pipeline_summary._deserialize_json(
                item
            )
        )
    return out
