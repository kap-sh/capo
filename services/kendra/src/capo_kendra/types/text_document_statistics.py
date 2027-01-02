"""Generated from Smithy shape ``com.amazonaws.kendra#TextDocumentStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.indexed_text_bytes
    import capo_kendra.types.indexed_text_documents_count


class TextDocumentStatistics(TypedDict, closed=True):
    indexed_text_documents_count: (
        "capo_kendra.types.indexed_text_documents_count.IndexedTextDocumentsCount"
    )
    """<p>The number of text documents indexed.</p>"""
    indexed_text_bytes: "capo_kendra.types.indexed_text_bytes.IndexedTextBytes"
    """<p>The total size, in bytes, of the indexed documents.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TextDocumentStatistics:
    out: TextDocumentStatistics = {}  # type: ignore[typeddict-item]
    if data.get("IndexedTextDocumentsCount") is not None:
        out["indexed_text_documents_count"] = data["IndexedTextDocumentsCount"]
    else:
        out["indexed_text_documents_count"] = 0
    if data.get("IndexedTextBytes") is not None:
        out["indexed_text_bytes"] = data["IndexedTextBytes"]
    else:
        out["indexed_text_bytes"] = 0
    return out
