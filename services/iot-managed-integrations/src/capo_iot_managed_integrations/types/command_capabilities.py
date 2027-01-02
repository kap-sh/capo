"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CommandCapabilities``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.command_capability

CommandCapabilities: TypeAlias = list[
    "capo_iot_managed_integrations.types.command_capability.CommandCapability"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CommandCapabilities) -> list:
    import capo_iot_managed_integrations.types.command_capability

    out: list = []
    for item in value:
        out.append(
            capo_iot_managed_integrations.types.command_capability._serialize_json(item)
        )
    return out


def _redact_sensitive(value: CommandCapabilities) -> list[Any]:
    import capo_iot_managed_integrations.types.command_capability

    return [
        capo_iot_managed_integrations.types.command_capability._redact_sensitive(item)
        for item in value
    ]
