"""Generated from Smithy shape ``com.amazonaws.devopsguru#RemoveNotificationChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.notification_channel_id


class RemoveNotificationChannelRequest(TypedDict, closed=True):
    id: "capo_devops_guru.types.notification_channel_id.NotificationChannelId"
    """<p> The ID of the notification channel to be removed. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemoveNotificationChannelRequest) -> dict:
    out: dict = {}
    return out
