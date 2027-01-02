"""Generated from Smithy shape ``com.amazonaws.mediaconnect#MessageDetail``."""

from typing_extensions import NotRequired, TypedDict


class MessageDetail(TypedDict, closed=True):
    code: NotRequired["str"]
    """<p> The error code.</p>"""
    message: NotRequired["str"]
    """<p> The specific error message that MediaConnect returns to help you understand the reason that the request did not succeed.</p>"""
    resource_name: NotRequired["str"]
    """<p> The name of the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MessageDetail:
    out: MessageDetail = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    return out
