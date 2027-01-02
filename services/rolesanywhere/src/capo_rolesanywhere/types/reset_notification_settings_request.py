"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#ResetNotificationSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rolesanywhere.types.notification_setting_keys
    import capo_rolesanywhere.types.uuid


class ResetNotificationSettingsRequest(TypedDict, closed=True):
    trust_anchor_id: "capo_rolesanywhere.types.uuid.Uuid"
    """<p>The unique identifier of the trust anchor.</p>"""
    notification_setting_keys: (
        "capo_rolesanywhere.types.notification_setting_keys.NotificationSettingKeys"
    )
    """<p>A list of notification setting keys to reset. A notification setting key includes the event and the channel. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResetNotificationSettingsRequest) -> dict:
    out: dict = {}
    out["trustAnchorId"] = value["trust_anchor_id"]
    import capo_rolesanywhere.types.notification_setting_keys

    out["notificationSettingKeys"] = (
        capo_rolesanywhere.types.notification_setting_keys._serialize_json(
            value["notification_setting_keys"]
        )
    )
    return out
