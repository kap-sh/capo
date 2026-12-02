"""Generated from Smithy shape ``com.amazonaws.backupexternal#Notification``."""

from typing_extensions import TypedDict


class Notification(TypedDict, closed=True):
    message: "str"
    """The notification message."""


# --- restJson1 ser/de ---
def serialize_json(value: Notification) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    return out


def deserialize_json(data: dict) -> Notification:
    out: Notification = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out
