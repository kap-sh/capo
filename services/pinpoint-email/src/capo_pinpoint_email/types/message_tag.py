"""Generated from Smithy shape ``com.amazonaws.pinpointemail#MessageTag``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.message_tag_name
    import capo_pinpoint_email.types.message_tag_value


class MessageTag(TypedDict, closed=True):
    name: "capo_pinpoint_email.types.message_tag_name.MessageTagName"
    """<p>The name of the message tag. The message tag name has to meet the following criteria:</p> <ul> <li> <p>It can only contain ASCII letters (a–z, A–Z), numbers (0–9), underscores (_), or dashes (-).</p> </li> <li> <p>It can contain no more than 256 characters.</p> </li> </ul>"""
    value: "capo_pinpoint_email.types.message_tag_value.MessageTagValue"
    """<p>The value of the message tag. The message tag value has to meet the following criteria:</p> <ul> <li> <p>It can only contain ASCII letters (a–z, A–Z), numbers (0–9), underscores (_), or dashes (-).</p> </li> <li> <p>It can contain no more than 256 characters.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MessageTag) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    out["Value"] = value["value"]
    return out
