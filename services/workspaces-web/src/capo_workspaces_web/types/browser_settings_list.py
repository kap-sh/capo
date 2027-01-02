"""Generated from Smithy shape ``com.amazonaws.workspacesweb#BrowserSettingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.browser_settings_summary

BrowserSettingsList: TypeAlias = list[
    "capo_workspaces_web.types.browser_settings_summary.BrowserSettingsSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BrowserSettingsList:
    import capo_workspaces_web.types.browser_settings_summary

    out: BrowserSettingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_web.types.browser_settings_summary._deserialize_json(item)
        )
    return out
