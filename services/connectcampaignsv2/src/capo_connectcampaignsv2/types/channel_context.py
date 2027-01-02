"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#ChannelContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.web_notification_context


class ChannelContext(TypedDict, closed=True):
    web_notification_context: NotRequired[
        "capo_connectcampaignsv2.types.web_notification_context.WebNotificationContext"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelContext) -> dict:
    out: dict = {}
    if "web_notification_context" in value:
        import capo_connectcampaignsv2.types.web_notification_context

        out["webNotificationContext"] = (
            capo_connectcampaignsv2.types.web_notification_context._serialize_json(
                value["web_notification_context"]
            )
        )
    return out
