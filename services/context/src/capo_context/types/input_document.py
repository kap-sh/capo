"""Generated from Smithy shape ``com.amazonaws.context#InputDocument``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.document_bytes
    import capo_context.types.document_content_type
    import capo_context.types.document_name


class InputDocument(TypedDict, closed=True):
    name: "capo_context.types.document_name.DocumentName"
    """<p>The name of the document. The name must be unique within the request.</p>"""
    content_type: "capo_context.types.document_content_type.DocumentContentType"
    """<p>You must specify a content type that the task configuration accepts. Otherwise, the request fails with ValidationException.</p>"""
    content: "capo_context.types.document_bytes.DocumentBytes"
    """<p>The content of the document. All the documents in one request can total at most 10,485,760 bytes (10 MiB).</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InputDocument) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_context.types.document_content_type

    out["contentType"] = capo_context.types.document_content_type._serialize_cbor(
        value["content_type"]
    )
    import capo_context.types.document_bytes

    out["content"] = capo_context.types.document_bytes._serialize_cbor(value["content"])
    return out


def _redact_sensitive(value: InputDocument) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
