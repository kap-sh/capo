"""Generated from Smithy shape ``com.amazonaws.notifications#DeregisterNotificationHubRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_notifications.types.region


class DeregisterNotificationHubRequest(TypedDict, closed=True):
    notification_hub_region: "capo_notifications.types.region.Region"
    """<p>The <code>NotificationHub</code> Region.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeregisterNotificationHubRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeregisterNotificationHubRequest:
    out: DeregisterNotificationHubRequest = {}  # type: ignore[typeddict-item]
    if data.get("notificationHubRegion") is not None:
        out["notification_hub_region"] = data["notificationHubRegion"]
    else:
        out["notification_hub_region"] = ""
    return out
