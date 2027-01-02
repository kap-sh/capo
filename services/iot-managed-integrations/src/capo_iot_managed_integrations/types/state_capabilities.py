"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#StateCapabilities``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.state_capability

StateCapabilities: TypeAlias = list[
    "capo_iot_managed_integrations.types.state_capability.StateCapability"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StateCapabilities:
    import capo_iot_managed_integrations.types.state_capability

    out: StateCapabilities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.state_capability._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: StateCapabilities) -> list[Any]:
    import capo_iot_managed_integrations.types.state_capability

    return [
        capo_iot_managed_integrations.types.state_capability._redact_sensitive(item)
        for item in value
    ]
