"""Generated from Smithy shape ``com.amazonaws.connect#InboundEmailContent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.inbound_message_source_type
    import capo_connect.types.inbound_raw_message


class InboundEmailContent(TypedDict, closed=True):
    message_source_type: (
        "capo_connect.types.inbound_message_source_type.InboundMessageSourceType"
    )
    """<p>The message source type, that is, <code>RAW</code>.</p>"""
    raw_message: NotRequired["capo_connect.types.inbound_raw_message.InboundRawMessage"]
    """<p>The raw email body content.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InboundEmailContent) -> dict:
    out: dict = {}
    import capo_connect.types.inbound_message_source_type

    out["MessageSourceType"] = (
        capo_connect.types.inbound_message_source_type._serialize_json(
            value["message_source_type"]
        )
    )
    if "raw_message" in value:
        import capo_connect.types.inbound_raw_message

        out["RawMessage"] = capo_connect.types.inbound_raw_message._serialize_json(
            value["raw_message"]
        )
    return out


def _redact_sensitive(value: InboundEmailContent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "raw_message" in value:
        import capo_connect.types.inbound_raw_message

        out["raw_message"] = capo_connect.types.inbound_raw_message._redact_sensitive(
            value["raw_message"]
        )
    return out
