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
def serialize_cbor(value: InputDocument) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_context.types.document_content_type

    out["contentType"] = capo_context.types.document_content_type.serialize_cbor(
        value["content_type"]
    )
    import capo_context.types.document_bytes

    out["content"] = capo_context.types.document_bytes.serialize_cbor(value["content"])
    return out


def deserialize_cbor(data: dict) -> InputDocument:
    out: InputDocument = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("contentType") is not None:
        import capo_context.types.document_content_type

        out["content_type"] = capo_context.types.document_content_type.deserialize_cbor(
            data["contentType"]
        )
    else:
        import typing

        out["content_type"] = typing.cast(
            "capo_context.types.document_content_type.DocumentContentType", ""
        )
    if data.get("content") is not None:
        import capo_context.types.document_bytes

        out["content"] = capo_context.types.document_bytes.deserialize_cbor(
            data["content"]
        )
    else:
        out["content"] = b""
    return out


def redact_sensitive(value: InputDocument) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
