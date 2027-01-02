"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#StateEndpoint``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.endpoint_id
    import capo_iot_managed_integrations.types.state_capabilities


class StateEndpoint(TypedDict, closed=True):
    endpoint_id: "capo_iot_managed_integrations.types.endpoint_id.EndpointId"
    """<p>Numeric identifier of the endpoint</p>"""
    capabilities: (
        "capo_iot_managed_integrations.types.state_capabilities.StateCapabilities"
    )
    """<p>Describe the endpoint with an id, a name, and the relevant capabilities for the reporting state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StateEndpoint:
    out: StateEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("endpointId") is not None:
        out["endpoint_id"] = data["endpointId"]
    else:
        out["endpoint_id"] = ""
    if data.get("capabilities") is not None:
        import capo_iot_managed_integrations.types.state_capabilities

        out["capabilities"] = (
            capo_iot_managed_integrations.types.state_capabilities._deserialize_json(
                data["capabilities"]
            )
        )
    else:
        out["capabilities"] = []
    return out


def _redact_sensitive(value: StateEndpoint) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "capabilities" in value:
        import capo_iot_managed_integrations.types.state_capabilities

        out["capabilities"] = (
            capo_iot_managed_integrations.types.state_capabilities._redact_sensitive(
                value["capabilities"]
            )
        )
    return out
