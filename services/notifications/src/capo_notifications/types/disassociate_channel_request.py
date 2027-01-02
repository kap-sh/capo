"""Generated from Smithy shape ``com.amazonaws.notifications#DisassociateChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_notifications.types.channel_arn
    import capo_notifications.types.notification_configuration_arn


class DisassociateChannelRequest(TypedDict, closed=True):
    arn: "capo_notifications.types.channel_arn.ChannelArn"
    """<p>The Amazon Resource Name (ARN) of the Channel to disassociate.</p>"""
    notification_configuration_arn: "capo_notifications.types.notification_configuration_arn.NotificationConfigurationArn"
    """<p>The ARN of the <code>NotificationConfiguration</code> to disassociate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateChannelRequest) -> dict:
    out: dict = {}
    out["notificationConfigurationArn"] = value["notification_configuration_arn"]
    return out
