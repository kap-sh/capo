"""Generated from Smithy shape ``com.amazonaws.qbusiness#TextDocumentStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.indexed_text_bytes
    import capo_qbusiness.types.indexed_text_document


class TextDocumentStatistics(TypedDict, closed=True):
    indexed_text_bytes: NotRequired[
        "capo_qbusiness.types.indexed_text_bytes.IndexedTextBytes"
    ]
    """<p>The total size, in bytes, of the indexed documents.</p>"""
    indexed_text_document_count: NotRequired[
        "capo_qbusiness.types.indexed_text_document.IndexedTextDocument"
    ]
    """<p>The number of text documents indexed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TextDocumentStatistics:
    out: TextDocumentStatistics = {}  # type: ignore[typeddict-item]
    if data.get("indexedTextBytes") is not None:
        out["indexed_text_bytes"] = data["indexedTextBytes"]
    if data.get("indexedTextDocumentCount") is not None:
        out["indexed_text_document_count"] = data["indexedTextDocumentCount"]
    return out
