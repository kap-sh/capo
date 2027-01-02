"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#TelemetrySourceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.telemetry_source_type

TelemetrySourceTypes: TypeAlias = list[
    "capo_observabilityadmin.types.telemetry_source_type.TelemetrySourceType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TelemetrySourceTypes) -> list:
    import capo_observabilityadmin.types.telemetry_source_type

    out: list = []
    for item in value:
        out.append(
            capo_observabilityadmin.types.telemetry_source_type._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> TelemetrySourceTypes:
    import capo_observabilityadmin.types.telemetry_source_type

    out: TelemetrySourceTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.telemetry_source_type._deserialize_json(item)
        )
    return out
