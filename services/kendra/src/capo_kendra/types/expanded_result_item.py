"""Generated from Smithy shape ``com.amazonaws.kendra#ExpandedResultItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.document_attribute_list
    import capo_kendra.types.document_id
    import capo_kendra.types.result_id
    import capo_kendra.types.text_with_highlights
    import capo_kendra.types.url


class ExpandedResultItem(TypedDict, closed=True):
    id: NotRequired["capo_kendra.types.result_id.ResultId"]
    """<p>The identifier for the expanded result.</p>"""
    document_id: NotRequired["capo_kendra.types.document_id.DocumentId"]
    """<p>The idenitifier of the document.</p>"""
    document_title: NotRequired[
        "capo_kendra.types.text_with_highlights.TextWithHighlights"
    ]
    document_excerpt: NotRequired[
        "capo_kendra.types.text_with_highlights.TextWithHighlights"
    ]
    document_uri: NotRequired["capo_kendra.types.url.Url"]
    """<p>The URI of the original location of the document.</p>"""
    document_attributes: NotRequired[
        "capo_kendra.types.document_attribute_list.DocumentAttributeList"
    ]
    """<p>An array of document attributes assigned to a document in the search results. For example, the document author ("_author") or the source URI ("_source_uri") of the document.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExpandedResultItem:
    out: ExpandedResultItem = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("DocumentId") is not None:
        out["document_id"] = data["DocumentId"]
    if data.get("DocumentTitle") is not None:
        import capo_kendra.types.text_with_highlights

        out["document_title"] = (
            capo_kendra.types.text_with_highlights._deserialize_aws_json_1_1(
                data["DocumentTitle"]
            )
        )
    if data.get("DocumentExcerpt") is not None:
        import capo_kendra.types.text_with_highlights

        out["document_excerpt"] = (
            capo_kendra.types.text_with_highlights._deserialize_aws_json_1_1(
                data["DocumentExcerpt"]
            )
        )
    if data.get("DocumentURI") is not None:
        out["document_uri"] = data["DocumentURI"]
    if data.get("DocumentAttributes") is not None:
        import capo_kendra.types.document_attribute_list

        out["document_attributes"] = (
            capo_kendra.types.document_attribute_list._deserialize_aws_json_1_1(
                data["DocumentAttributes"]
            )
        )
    return out
