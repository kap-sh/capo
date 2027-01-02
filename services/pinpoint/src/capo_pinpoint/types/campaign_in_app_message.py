"""Generated from Smithy shape ``com.amazonaws.pinpoint#CampaignInAppMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.layout
    import capo_pinpoint.types.list_of_in_app_message_content
    import capo_pinpoint.types.map_of__string


class CampaignInAppMessage(TypedDict, closed=True):
    body: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The message body of the notification, the email body or the text message.</p>"""
    content: NotRequired[
        "capo_pinpoint.types.list_of_in_app_message_content.ListOfInAppMessageContent"
    ]
    """<p>In-app message content.</p>"""
    custom_config: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>Custom config to be sent to client.</p>"""
    layout: NotRequired["capo_pinpoint.types.layout.Layout"]
    """<p>In-app message layout.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CampaignInAppMessage) -> dict:
    out: dict = {}
    if "body" in value:
        out["Body"] = value["body"]
    if "content" in value:
        import capo_pinpoint.types.list_of_in_app_message_content

        out["Content"] = (
            capo_pinpoint.types.list_of_in_app_message_content._serialize_json(
                value["content"]
            )
        )
    if "custom_config" in value:
        import capo_pinpoint.types.map_of__string

        out["CustomConfig"] = capo_pinpoint.types.map_of__string._serialize_json(
            value["custom_config"]
        )
    if "layout" in value:
        import capo_pinpoint.types.layout

        out["Layout"] = capo_pinpoint.types.layout._serialize_json(value["layout"])
    return out


def _deserialize_json(data: dict) -> CampaignInAppMessage:
    out: CampaignInAppMessage = {}  # type: ignore[typeddict-item]
    if data.get("Body") is not None:
        out["body"] = data["Body"]
    if data.get("Content") is not None:
        import capo_pinpoint.types.list_of_in_app_message_content

        out["content"] = (
            capo_pinpoint.types.list_of_in_app_message_content._deserialize_json(
                data["Content"]
            )
        )
    if data.get("CustomConfig") is not None:
        import capo_pinpoint.types.map_of__string

        out["custom_config"] = capo_pinpoint.types.map_of__string._deserialize_json(
            data["CustomConfig"]
        )
    if data.get("Layout") is not None:
        import capo_pinpoint.types.layout

        out["layout"] = capo_pinpoint.types.layout._deserialize_json(data["Layout"])
    return out
