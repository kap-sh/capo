"""Generated from Smithy shape ``com.amazonaws.notifications#GetNotificationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_notifications.types.notification_configuration_arn


class GetNotificationConfigurationRequest(TypedDict, closed=True):
    arn: "capo_notifications.types.notification_configuration_arn.NotificationConfigurationArn"
    """<p>The Amazon Resource Name (ARN) of the <code>NotificationConfiguration</code> to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetNotificationConfigurationRequest) -> dict:
    out: dict = {}
    return out
