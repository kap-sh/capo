"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#NotificationSettingDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rolesanywhere.types.notification_setting_detail

NotificationSettingDetails: TypeAlias = list[
    "capo_rolesanywhere.types.notification_setting_detail.NotificationSettingDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationSettingDetails:
    import capo_rolesanywhere.types.notification_setting_detail

    out: NotificationSettingDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rolesanywhere.types.notification_setting_detail._deserialize_json(item)
        )
    return out
