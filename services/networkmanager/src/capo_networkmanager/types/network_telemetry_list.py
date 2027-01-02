"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkTelemetryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.network_telemetry

NetworkTelemetryList: TypeAlias = list[
    "capo_networkmanager.types.network_telemetry.NetworkTelemetry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkTelemetryList:
    import capo_networkmanager.types.network_telemetry

    out: NetworkTelemetryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.network_telemetry._deserialize_json(item))
    return out
