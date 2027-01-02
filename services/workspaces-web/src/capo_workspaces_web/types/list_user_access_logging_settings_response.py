"""Generated from Smithy shape ``com.amazonaws.workspacesweb#ListUserAccessLoggingSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.pagination_token
    import capo_workspaces_web.types.user_access_logging_settings_list


class ListUserAccessLoggingSettingsResponse(TypedDict, closed=True):
    user_access_logging_settings: NotRequired[
        "capo_workspaces_web.types.user_access_logging_settings_list.UserAccessLoggingSettingsList"
    ]
    """<p>The user access logging settings.</p>"""
    next_token: NotRequired[
        "capo_workspaces_web.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token used to retrieve the next page of results for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUserAccessLoggingSettingsResponse:
    out: ListUserAccessLoggingSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("userAccessLoggingSettings") is not None:
        import capo_workspaces_web.types.user_access_logging_settings_list

        out["user_access_logging_settings"] = (
            capo_workspaces_web.types.user_access_logging_settings_list._deserialize_json(
                data["userAccessLoggingSettings"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
