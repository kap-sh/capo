"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#BidirectionalInputPayloadPart``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_runtime._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.part_body


class BidirectionalInputPayloadPart(TypedDict, closed=True):
    bytes: NotRequired["capo_bedrock_runtime.types.part_body.PartBody"]
    """<p>The audio content for the bidirectional input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BidirectionalInputPayloadPart) -> dict:
    out: dict = {}
    if "bytes" in value:
        import capo_bedrock_runtime.types.part_body

        out["bytes"] = capo_bedrock_runtime.types.part_body._serialize_json(
            value["bytes"]
        )
    return out


def _serialize_event_json(value: BidirectionalInputPayloadPart) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "chunk",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
