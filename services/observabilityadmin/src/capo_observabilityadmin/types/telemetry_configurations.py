"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#TelemetryConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.telemetry_configuration

TelemetryConfigurations: TypeAlias = list[
    "capo_observabilityadmin.types.telemetry_configuration.TelemetryConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TelemetryConfigurations:
    import capo_observabilityadmin.types.telemetry_configuration

    out: TelemetryConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.telemetry_configuration._deserialize_json(
                item
            )
        )
    return out
