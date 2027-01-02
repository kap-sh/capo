"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#PutHubConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.hub_token_timer_expiry_setting_in_seconds


class PutHubConfigurationResponse(TypedDict, closed=True):
    hub_token_timer_expiry_setting_in_seconds: NotRequired[
        "capo_iot_managed_integrations.types.hub_token_timer_expiry_setting_in_seconds.HubTokenTimerExpirySettingInSeconds"
    ]
    """<p>A user-defined integer value that represents the hub token timer expiry setting in seconds.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutHubConfigurationResponse:
    out: PutHubConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("HubTokenTimerExpirySettingInSeconds") is not None:
        out["hub_token_timer_expiry_setting_in_seconds"] = data[
            "HubTokenTimerExpirySettingInSeconds"
        ]
    return out
