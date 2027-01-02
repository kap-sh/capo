"""Generated from Smithy shape ``com.amazonaws.workspacesweb#IpAccessSettingsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.ip_access_settings_summary

IpAccessSettingsList: TypeAlias = list[
    "capo_workspaces_web.types.ip_access_settings_summary.IpAccessSettingsSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IpAccessSettingsList:
    import capo_workspaces_web.types.ip_access_settings_summary

    out: IpAccessSettingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_web.types.ip_access_settings_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: IpAccessSettingsList) -> list[Any]:
    import capo_workspaces_web.types.ip_access_settings_summary

    return [
        capo_workspaces_web.types.ip_access_settings_summary._redact_sensitive(item)
        for item in value
    ]
