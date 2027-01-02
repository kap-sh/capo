"""Generated from Smithy shape ``com.amazonaws.workspacesweb#NetworkSettingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.network_settings_summary

NetworkSettingsList: TypeAlias = list[
    "capo_workspaces_web.types.network_settings_summary.NetworkSettingsSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkSettingsList:
    import capo_workspaces_web.types.network_settings_summary

    out: NetworkSettingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_web.types.network_settings_summary._deserialize_json(item)
        )
    return out
