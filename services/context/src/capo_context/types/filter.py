"""Generated from Smithy shape ``com.amazonaws.context#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.file_type
    import capo_context.types.tag_set


class Filter(TypedDict, closed=True):
    file_type: NotRequired["capo_context.types.file_type.FileType"]
    """<p>The file type to match, for example PDF or DOCX. Applies only to BEDROCK_KNOWLEDGE_BASE connections.</p>"""
    exclude_tags: NotRequired["capo_context.types.tag_set.TagSet"]
    """<p>The tags to exclude: 1–25 strings, each 1–256 characters. Applies to all connection types. You can't specify both <code>excludeTags</code> and <code>includeTags</code> in one filter.</p>"""
    include_tags: NotRequired["capo_context.types.tag_set.TagSet"]
    """<p>The tags to include: 1–25 strings, each 1–256 characters. Applies to all connection types. You can't specify both <code>includeTags</code> and <code>excludeTags</code> in one filter.</p>"""
    updated_after: NotRequired["datetime.datetime"]
    """<p>Documents updated after this time match. Applies to all connection types.</p>"""
    created_after: NotRequired["datetime.datetime"]
    """<p>Documents created after this time match. Applies only to <code>BEDROCK_KNOWLEDGE_BASE</code> connections. For other connection types, it doesn't exclude any document.</p>"""
    max_document_size_bytes: NotRequired["int"]
    """<p>The maximum document size, in bytes. Applies only to BEDROCK_KNOWLEDGE_BASE connections. Documents larger than this are filtered out. If you omit it, there is no size limit. Range: 1 to 52,428,800 bytes (50 MiB).</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Filter) -> dict:
    out: dict = {}
    if "file_type" in value:
        out["fileType"] = value["file_type"]
    if "exclude_tags" in value:
        import capo_context.types.tag_set

        out["excludeTags"] = capo_context.types.tag_set._serialize_cbor(
            value["exclude_tags"]
        )
    if "include_tags" in value:
        import capo_context.types.tag_set

        out["includeTags"] = capo_context.types.tag_set._serialize_cbor(
            value["include_tags"]
        )
    if "updated_after" in value:
        import capo_context.types._prelude.timestamp

        out["updatedAfter"] = capo_context.types._prelude.timestamp._serialize_cbor(
            value["updated_after"]
        )
    if "created_after" in value:
        import capo_context.types._prelude.timestamp

        out["createdAfter"] = capo_context.types._prelude.timestamp._serialize_cbor(
            value["created_after"]
        )
    if "max_document_size_bytes" in value:
        out["maxDocumentSizeBytes"] = value["max_document_size_bytes"]
    return out


def _deserialize_cbor(data: dict) -> Filter:
    out: Filter = {}  # type: ignore[typeddict-item]
    if data.get("fileType") is not None:
        out["file_type"] = data["fileType"]
    if data.get("excludeTags") is not None:
        import capo_context.types.tag_set

        out["exclude_tags"] = capo_context.types.tag_set._deserialize_cbor(
            data["excludeTags"]
        )
    if data.get("includeTags") is not None:
        import capo_context.types.tag_set

        out["include_tags"] = capo_context.types.tag_set._deserialize_cbor(
            data["includeTags"]
        )
    if data.get("updatedAfter") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_after"] = capo_context.types._prelude.timestamp._deserialize_cbor(
            data["updatedAfter"]
        )
    if data.get("createdAfter") is not None:
        import capo_context.types._prelude.timestamp

        out["created_after"] = capo_context.types._prelude.timestamp._deserialize_cbor(
            data["createdAfter"]
        )
    if data.get("maxDocumentSizeBytes") is not None:
        out["max_document_size_bytes"] = data["maxDocumentSizeBytes"]
    return out
