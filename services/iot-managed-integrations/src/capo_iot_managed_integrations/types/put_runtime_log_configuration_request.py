"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#PutRuntimeLogConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.managed_thing_id
    import capo_iot_managed_integrations.types.runtime_log_configurations


class PutRuntimeLogConfigurationRequest(TypedDict, closed=True):
    managed_thing_id: (
        "capo_iot_managed_integrations.types.managed_thing_id.ManagedThingId"
    )
    """<p>The id for a managed thing.</p>"""
    runtime_log_configurations: "capo_iot_managed_integrations.types.runtime_log_configurations.RuntimeLogConfigurations"
    """<p>The runtime log configuration for a managed thing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutRuntimeLogConfigurationRequest) -> dict:
    out: dict = {}
    import capo_iot_managed_integrations.types.runtime_log_configurations

    out["RuntimeLogConfigurations"] = (
        capo_iot_managed_integrations.types.runtime_log_configurations._serialize_json(
            value["runtime_log_configurations"]
        )
    )
    return out
