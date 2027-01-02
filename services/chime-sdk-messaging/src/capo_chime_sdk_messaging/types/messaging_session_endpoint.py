"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#MessagingSessionEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.url_type


class MessagingSessionEndpoint(TypedDict, closed=True):
    url: NotRequired["capo_chime_sdk_messaging.types.url_type.UrlType"]
    """<p>The endpoint to which you establish a websocket connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MessagingSessionEndpoint:
    out: MessagingSessionEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
