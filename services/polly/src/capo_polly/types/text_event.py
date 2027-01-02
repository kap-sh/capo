"""Generated from Smithy shape ``com.amazonaws.polly#TextEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_polly._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_polly.types.flush_stream_configuration
    import capo_polly.types.text
    import capo_polly.types.text_type


class TextEvent(TypedDict, closed=True):
    text: "capo_polly.types.text.Text"
    """<p>The text content to synthesize. If you specify <code>ssml</code> as the <code>TextType</code>, follow the SSML format for the input text.</p>"""
    text_type: NotRequired["capo_polly.types.text_type.TextType"]
    """<p>Specifies whether the input text is plain text or SSML. Default: plain text.</p>"""
    flush_stream_configuration: NotRequired[
        "capo_polly.types.flush_stream_configuration.FlushStreamConfiguration"
    ]
    """<p>Configuration for controlling when synthesized audio flushes to the output stream.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TextEvent) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    if "text_type" in value:
        import capo_polly.types.text_type

        out["TextType"] = capo_polly.types.text_type._serialize_json(value["text_type"])
    if "flush_stream_configuration" in value:
        import capo_polly.types.flush_stream_configuration

        out["FlushStreamConfiguration"] = (
            capo_polly.types.flush_stream_configuration._serialize_json(
                value["flush_stream_configuration"]
            )
        )
    return out


def _serialize_event_json(value: TextEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "TextEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
