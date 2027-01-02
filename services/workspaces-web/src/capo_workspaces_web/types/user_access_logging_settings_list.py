"""Generated from Smithy shape ``com.amazonaws.workspacesweb#UserAccessLoggingSettingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.user_access_logging_settings_summary

UserAccessLoggingSettingsList: TypeAlias = list[
    "capo_workspaces_web.types.user_access_logging_settings_summary.UserAccessLoggingSettingsSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserAccessLoggingSettingsList:
    import capo_workspaces_web.types.user_access_logging_settings_summary

    out: UserAccessLoggingSettingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_web.types.user_access_logging_settings_summary._deserialize_json(
                item
            )
        )
    return out
