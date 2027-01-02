"""Generated from Smithy shape ``com.amazonaws.context#Message``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.message_content
    import capo_context.types.message_role


class Message(TypedDict, closed=True):
    role: "capo_context.types.message_role.MessageRole"
    """<p>The role of the participant that produced this turn. Valid values:</p> <ul> <li> <p> <code>USER</code> - The user asked or said this turn.</p> </li> <li> <p> <code>ASSISTANT</code> - The assistant answered in this turn.</p> </li> </ul>"""
    content: "capo_context.types.message_content.MessageContent"
    """<p>The turn's text content.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Message) -> dict:
    out: dict = {}
    import capo_context.types.message_role

    out["role"] = capo_context.types.message_role._serialize_cbor(value["role"])
    out["content"] = value["content"]
    return out


def _redact_sensitive(value: Message) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
