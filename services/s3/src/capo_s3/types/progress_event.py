"""Generated from Smithy shape ``com.amazonaws.s3#ProgressEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.eventstream import Message
from capo_s3._protocol.xml import Element, fromstring

if TYPE_CHECKING:
    import capo_s3.types.progress


class ProgressEvent(TypedDict, closed=True):
    details: NotRequired["capo_s3.types.progress.Progress"]
    """<p>The Progress event details.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ProgressEvent:
    out: ProgressEvent = {}  # type: ignore[typeddict-item]
    return out


def _deserialize_event_xml(message: Message) -> ProgressEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ProgressEvent = {}  # type: ignore[typeddict-item]
    if payload:
        import capo_s3.types.progress

        out["details"] = capo_s3.types.progress._deserialize_xml(fromstring(payload))
    return out
