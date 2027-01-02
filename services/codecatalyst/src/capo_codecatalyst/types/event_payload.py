"""Generated from Smithy shape ``com.amazonaws.codecatalyst#EventPayload``."""

from typing_extensions import NotRequired, TypedDict


class EventPayload(TypedDict, closed=True):
    content_type: NotRequired["str"]
    """<p>The type of content in the event payload.</p>"""
    data: NotRequired["str"]
    """<p>The data included in the event payload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventPayload:
    out: EventPayload = {}  # type: ignore[typeddict-item]
    if data.get("contentType") is not None:
        out["content_type"] = data["contentType"]
    if data.get("data") is not None:
        out["data"] = data["data"]
    return out
