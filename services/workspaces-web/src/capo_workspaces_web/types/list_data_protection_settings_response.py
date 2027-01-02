"""Generated from Smithy shape ``com.amazonaws.workspacesweb#ListDataProtectionSettingsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.data_protection_settings_list
    import capo_workspaces_web.types.pagination_token


class ListDataProtectionSettingsResponse(TypedDict, closed=True):
    data_protection_settings: NotRequired[
        "capo_workspaces_web.types.data_protection_settings_list.DataProtectionSettingsList"
    ]
    """<p>The data protection settings.</p>"""
    next_token: NotRequired[
        "capo_workspaces_web.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token used to retrieve the next page of results for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataProtectionSettingsResponse:
    out: ListDataProtectionSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataProtectionSettings") is not None:
        import capo_workspaces_web.types.data_protection_settings_list

        out["data_protection_settings"] = (
            capo_workspaces_web.types.data_protection_settings_list._deserialize_json(
                data["dataProtectionSettings"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListDataProtectionSettingsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data_protection_settings" in value:
        import capo_workspaces_web.types.data_protection_settings_list

        out["data_protection_settings"] = (
            capo_workspaces_web.types.data_protection_settings_list._redact_sensitive(
                value["data_protection_settings"]
            )
        )
    return out
