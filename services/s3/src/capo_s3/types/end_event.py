"""Generated from Smithy shape ``com.amazonaws.s3#EndEvent``."""

from typing_extensions import TypedDict

from capo_s3._protocol.eventstream import Message
from capo_s3._protocol.xml import Element, fromstring


class EndEvent(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> EndEvent:
    out: EndEvent = {}  # type: ignore[typeddict-item]
    return out


def _deserialize_event_xml(message: Message) -> EndEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: EndEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_xml(fromstring(payload))
    return out
