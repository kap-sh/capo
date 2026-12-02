"""Generated from Smithy shape ``com.amazonaws.context#TaskDocument``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.document_content_type
    import capo_context.types.document_name


class TaskDocument(TypedDict, closed=True):
    name: "capo_context.types.document_name.DocumentName"
    """<p>The name of the document, as given in the StartTask request.</p>"""
    size_bytes: "int"
    """<p>The size of the document's content, in bytes.</p>"""
    content_type: "capo_context.types.document_content_type.DocumentContentType"
    """<p>The content type of the document, as declared in the StartTask request.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskDocument) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["sizeBytes"] = value["size_bytes"]
    import capo_context.types.document_content_type

    out["contentType"] = capo_context.types.document_content_type.serialize_cbor(
        value["content_type"]
    )
    return out


def deserialize_cbor(data: dict) -> TaskDocument:
    out: TaskDocument = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("sizeBytes") is not None:
        out["size_bytes"] = data["sizeBytes"]
    else:
        out["size_bytes"] = 0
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
    return out


def redact_sensitive(value: TaskDocument) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
