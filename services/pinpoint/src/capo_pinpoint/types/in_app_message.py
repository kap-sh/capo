"""Generated from Smithy shape ``com.amazonaws.pinpoint#InAppMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.layout
    import capo_pinpoint.types.list_of_in_app_message_content
    import capo_pinpoint.types.map_of__string


class InAppMessage(TypedDict, closed=True):
    content: NotRequired[
        "capo_pinpoint.types.list_of_in_app_message_content.ListOfInAppMessageContent"
    ]
    """<p>In-app message content.</p>"""
    custom_config: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>Custom config to be sent to SDK.</p>"""
    layout: NotRequired["capo_pinpoint.types.layout.Layout"]
    """<p>The layout of the message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InAppMessage:
    out: InAppMessage = {}  # type: ignore[typeddict-item]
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
