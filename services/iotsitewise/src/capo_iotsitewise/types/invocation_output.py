"""Generated from Smithy shape ``com.amazonaws.iotsitewise#InvocationOutput``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iotsitewise._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_iotsitewise.types.citations
    import capo_iotsitewise.types.string


class InvocationOutput(TypedDict, closed=True):
    message: NotRequired["capo_iotsitewise.types.string.String"]
    """<p>The text message of the SiteWise Assistant's response.</p>"""
    citations: NotRequired["capo_iotsitewise.types.citations.Citations"]
    """<p>A list of citations, and related information for the SiteWise Assistant's response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvocationOutput:
    out: InvocationOutput = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("citations") is not None:
        import capo_iotsitewise.types.citations

        out["citations"] = capo_iotsitewise.types.citations._deserialize_json(
            data["citations"]
        )
    return out


def _deserialize_event_json(message: Message) -> InvocationOutput:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: InvocationOutput = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
