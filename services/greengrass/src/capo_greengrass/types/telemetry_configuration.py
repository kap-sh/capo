"""Generated from Smithy shape ``com.amazonaws.greengrass#TelemetryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.configuration_sync_status
    import capo_greengrass.types.telemetry


class TelemetryConfiguration(TypedDict, closed=True):
    configuration_sync_status: NotRequired[
        "capo_greengrass.types.configuration_sync_status.ConfigurationSyncStatus"
    ]
    """Synchronization status of the device reported configuration with the desired configuration."""
    telemetry: NotRequired["capo_greengrass.types.telemetry.Telemetry"]
    """Configure telemetry to be on or off."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TelemetryConfiguration:
    out: TelemetryConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSyncStatus") is not None:
        import capo_greengrass.types.configuration_sync_status

        out["configuration_sync_status"] = (
            capo_greengrass.types.configuration_sync_status._deserialize_json(
                data["ConfigurationSyncStatus"]
            )
        )
    if data.get("Telemetry") is not None:
        import capo_greengrass.types.telemetry

        out["telemetry"] = capo_greengrass.types.telemetry._deserialize_json(
            data["Telemetry"]
        )
    return out
