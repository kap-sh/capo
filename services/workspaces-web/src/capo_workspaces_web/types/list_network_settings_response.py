"""Generated from Smithy shape ``com.amazonaws.workspacesweb#ListNetworkSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.network_settings_list
    import capo_workspaces_web.types.pagination_token


class ListNetworkSettingsResponse(TypedDict, closed=True):
    network_settings: NotRequired[
        "capo_workspaces_web.types.network_settings_list.NetworkSettingsList"
    ]
    """<p>The network settings.</p>"""
    next_token: NotRequired[
        "capo_workspaces_web.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token used to retrieve the next page of results for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNetworkSettingsResponse:
    out: ListNetworkSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("networkSettings") is not None:
        import capo_workspaces_web.types.network_settings_list

        out["network_settings"] = (
            capo_workspaces_web.types.network_settings_list._deserialize_json(
                data["networkSettings"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
