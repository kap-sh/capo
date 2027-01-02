"""Generated from Smithy shape ``com.amazonaws.s3#ContinuationEvent``."""

from typing_extensions import TypedDict

from capo_s3._protocol.eventstream import Message
from capo_s3._protocol.xml import Element, fromstring


class ContinuationEvent(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ContinuationEvent:
    out: ContinuationEvent = {}  # type: ignore[typeddict-item]
    return out


def _deserialize_event_xml(message: Message) -> ContinuationEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ContinuationEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_xml(fromstring(payload))
    return out
