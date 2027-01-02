"""Generated from Smithy shape ``com.amazonaws.qbusiness#IndexStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.text_document_statistics


class IndexStatistics(TypedDict, closed=True):
    text_document_statistics: NotRequired[
        "capo_qbusiness.types.text_document_statistics.TextDocumentStatistics"
    ]
    """<p>The number of documents indexed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IndexStatistics:
    out: IndexStatistics = {}  # type: ignore[typeddict-item]
    if data.get("textDocumentStatistics") is not None:
        import capo_qbusiness.types.text_document_statistics

        out["text_document_statistics"] = (
            capo_qbusiness.types.text_document_statistics._deserialize_json(
                data["textDocumentStatistics"]
            )
        )
    return out
