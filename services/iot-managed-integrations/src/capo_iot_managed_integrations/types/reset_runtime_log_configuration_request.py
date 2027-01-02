"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ResetRuntimeLogConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.managed_thing_id


class ResetRuntimeLogConfigurationRequest(TypedDict, closed=True):
    managed_thing_id: (
        "capo_iot_managed_integrations.types.managed_thing_id.ManagedThingId"
    )
    """<p>The id of a managed thing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResetRuntimeLogConfigurationRequest) -> dict:
    out: dict = {}
    return out
