"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.message_data


class MessageInput(TypedDict, closed=True):
    value: "capo_qconnect.types.message_data.MessageData"
    """<p>The message input value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MessageInput) -> dict:
    out: dict = {}
    import capo_qconnect.types.message_data

    out["value"] = capo_qconnect.types.message_data._serialize_json(value["value"])
    return out


def _redact_sensitive(value: MessageInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        import capo_qconnect.types.message_data

        out["value"] = capo_qconnect.types.message_data._redact_sensitive(
            value["value"]
        )
    return out
