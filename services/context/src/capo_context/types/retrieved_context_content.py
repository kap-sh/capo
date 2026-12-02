"""Generated from Smithy shape ``com.amazonaws.context#RetrievedContextContent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.mime_type
    import capo_context.types.retrieved_byte_content
    import capo_context.types.retrieved_text_content


class RetrievedContextContent(TypedDict, closed=True):
    byte_content: NotRequired[
        "capo_context.types.retrieved_byte_content.RetrievedByteContent"
    ]
    """<p>The binary content of the retrieved entity.</p>"""
    text: NotRequired["capo_context.types.retrieved_text_content.RetrievedTextContent"]
    """<p>The text content of the retrieved entity.</p>"""
    mime_type: NotRequired["capo_context.types.mime_type.MimeType"]
    """<p>The Multipurpose Internet Mail Extensions (MIME) type of the retrieved content.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RetrievedContextContent) -> dict:
    out: dict = {}
    if "byte_content" in value:
        import capo_context.types.retrieved_byte_content

        out["byteContent"] = capo_context.types.retrieved_byte_content.serialize_cbor(
            value["byte_content"]
        )
    if "text" in value:
        out["text"] = value["text"]
    if "mime_type" in value:
        out["mimeType"] = value["mime_type"]
    return out


def deserialize_cbor(data: dict) -> RetrievedContextContent:
    out: RetrievedContextContent = {}  # type: ignore[typeddict-item]
    if data.get("byteContent") is not None:
        import capo_context.types.retrieved_byte_content

        out["byte_content"] = (
            capo_context.types.retrieved_byte_content.deserialize_cbor(
                data["byteContent"]
            )
        )
    if data.get("text") is not None:
        out["text"] = data["text"]
    if data.get("mimeType") is not None:
        out["mime_type"] = data["mimeType"]
    return out


def redact_sensitive(value: RetrievedContextContent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "byte_content" in value:
        out["byte_content"] = "*** Sensitive Data Redacted ***"
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    return out
