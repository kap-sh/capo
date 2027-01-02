"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#GetRuntimeLogConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.managed_thing_id
    import capo_iot_managed_integrations.types.runtime_log_configurations


class GetRuntimeLogConfigurationResponse(TypedDict, closed=True):
    managed_thing_id: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_id.ManagedThingId"
    ]
    """<p>The id for a managed thing.</p>"""
    runtime_log_configurations: NotRequired[
        "capo_iot_managed_integrations.types.runtime_log_configurations.RuntimeLogConfigurations"
    ]
    """<p>The runtime log configuration for a managed thing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRuntimeLogConfigurationResponse:
    out: GetRuntimeLogConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedThingId") is not None:
        out["managed_thing_id"] = data["ManagedThingId"]
    if data.get("RuntimeLogConfigurations") is not None:
        import capo_iot_managed_integrations.types.runtime_log_configurations

        out["runtime_log_configurations"] = (
            capo_iot_managed_integrations.types.runtime_log_configurations._deserialize_json(
                data["RuntimeLogConfigurations"]
            )
        )
    return out
