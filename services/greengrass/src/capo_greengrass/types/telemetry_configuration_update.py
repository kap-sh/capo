"""Generated from Smithy shape ``com.amazonaws.greengrass#TelemetryConfigurationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.telemetry


class TelemetryConfigurationUpdate(TypedDict, closed=True):
    telemetry: NotRequired["capo_greengrass.types.telemetry.Telemetry"]
    """Configure telemetry to be on or off."""


# --- restJson1 ser/de ---
def _serialize_json(value: TelemetryConfigurationUpdate) -> dict:
    out: dict = {}
    if "telemetry" in value:
        import capo_greengrass.types.telemetry

        out["Telemetry"] = capo_greengrass.types.telemetry._serialize_json(
            value["telemetry"]
        )
    return out
