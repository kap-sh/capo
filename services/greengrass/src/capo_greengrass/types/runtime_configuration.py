"""Generated from Smithy shape ``com.amazonaws.greengrass#RuntimeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.telemetry_configuration


class RuntimeConfiguration(TypedDict, closed=True):
    telemetry_configuration: NotRequired[
        "capo_greengrass.types.telemetry_configuration.TelemetryConfiguration"
    ]
    """Configuration for telemetry service."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RuntimeConfiguration:
    out: RuntimeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("TelemetryConfiguration") is not None:
        import capo_greengrass.types.telemetry_configuration

        out["telemetry_configuration"] = (
            capo_greengrass.types.telemetry_configuration._deserialize_json(
                data["TelemetryConfiguration"]
            )
        )
    return out
