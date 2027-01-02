"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#NotificationSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rolesanywhere.types.notification_setting

NotificationSettings: TypeAlias = list[
    "capo_rolesanywhere.types.notification_setting.NotificationSetting"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationSettings) -> list:
    import capo_rolesanywhere.types.notification_setting

    out: list = []
    for item in value:
        out.append(capo_rolesanywhere.types.notification_setting._serialize_json(item))
    return out
