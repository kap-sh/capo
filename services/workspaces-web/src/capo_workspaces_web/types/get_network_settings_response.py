"""Generated from Smithy shape ``com.amazonaws.workspacesweb#GetNetworkSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.network_settings


class GetNetworkSettingsResponse(TypedDict, closed=True):
    network_settings: NotRequired[
        "capo_workspaces_web.types.network_settings.NetworkSettings"
    ]
    """<p>The network settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNetworkSettingsResponse:
    out: GetNetworkSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("networkSettings") is not None:
        import capo_workspaces_web.types.network_settings

        out["network_settings"] = (
            capo_workspaces_web.types.network_settings._deserialize_json(
                data["networkSettings"]
            )
        )
    return out
