"""Generated from Smithy shape ``com.amazonaws.devopsguru#NotificationChannel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.notification_channel_config
    import capo_devops_guru.types.notification_channel_id


class NotificationChannel(TypedDict, closed=True):
    id: NotRequired[
        "capo_devops_guru.types.notification_channel_id.NotificationChannelId"
    ]
    """<p> The ID of a notification channel. </p>"""
    config: NotRequired[
        "capo_devops_guru.types.notification_channel_config.NotificationChannelConfig"
    ]
    """<p> A <code>NotificationChannelConfig</code> object that contains information about configured notification channels. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NotificationChannel:
    out: NotificationChannel = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Config") is not None:
        import capo_devops_guru.types.notification_channel_config

        out["config"] = (
            capo_devops_guru.types.notification_channel_config._deserialize_json(
                data["Config"]
            )
        )
    return out
