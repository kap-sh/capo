"""Generated from Smithy shape ``com.amazonaws.qbusiness#RelevantContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.document_attributes
    import capo_qbusiness.types.document_id
    import capo_qbusiness.types.score_attributes
    import capo_qbusiness.types.string
    import capo_qbusiness.types.title
    import capo_qbusiness.types.url


class RelevantContent(TypedDict, closed=True):
    content: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The actual content of the relevant item.</p>"""
    document_id: NotRequired["capo_qbusiness.types.document_id.DocumentId"]
    """<p>The unique identifier of the document containing the relevant content.</p>"""
    document_title: NotRequired["capo_qbusiness.types.title.Title"]
    """<p>The title of the document containing the relevant content.</p>"""
    document_uri: NotRequired["capo_qbusiness.types.url.Url"]
    """<p>The URI of the document containing the relevant content.</p>"""
    document_attributes: NotRequired[
        "capo_qbusiness.types.document_attributes.DocumentAttributes"
    ]
    """<p>Additional attributes of the document containing the relevant content.</p>"""
    score_attributes: NotRequired[
        "capo_qbusiness.types.score_attributes.ScoreAttributes"
    ]
    """<p>Attributes related to the relevance score of the content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RelevantContent:
    out: RelevantContent = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        out["content"] = data["content"]
    if data.get("documentId") is not None:
        out["document_id"] = data["documentId"]
    if data.get("documentTitle") is not None:
        out["document_title"] = data["documentTitle"]
    if data.get("documentUri") is not None:
        out["document_uri"] = data["documentUri"]
    if data.get("documentAttributes") is not None:
        import capo_qbusiness.types.document_attributes

        out["document_attributes"] = (
            capo_qbusiness.types.document_attributes._deserialize_json(
                data["documentAttributes"]
            )
        )
    if data.get("scoreAttributes") is not None:
        import capo_qbusiness.types.score_attributes

        out["score_attributes"] = (
            capo_qbusiness.types.score_attributes._deserialize_json(
                data["scoreAttributes"]
            )
        )
    return out
