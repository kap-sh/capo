"""Generated from Smithy shape ``com.amazonaws.kendra#RetrieveResultItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.content
    import capo_kendra.types.document_attribute_list
    import capo_kendra.types.document_id
    import capo_kendra.types.document_title
    import capo_kendra.types.result_id
    import capo_kendra.types.score_attributes
    import capo_kendra.types.url


class RetrieveResultItem(TypedDict, closed=True):
    id: NotRequired["capo_kendra.types.result_id.ResultId"]
    """<p>The identifier of the relevant passage result.</p>"""
    document_id: NotRequired["capo_kendra.types.document_id.DocumentId"]
    """<p>The identifier of the document.</p>"""
    document_title: NotRequired["capo_kendra.types.document_title.DocumentTitle"]
    """<p>The title of the document.</p>"""
    content: NotRequired["capo_kendra.types.content.Content"]
    """<p>The contents of the relevant passage.</p>"""
    document_uri: NotRequired["capo_kendra.types.url.Url"]
    """<p>The URI of the original location of the document.</p>"""
    document_attributes: NotRequired[
        "capo_kendra.types.document_attribute_list.DocumentAttributeList"
    ]
    """<p>An array of document fields/attributes assigned to a document in the search results. For example, the document author (<code>_author</code>) or the source URI (<code>_source_uri</code>) of the document.</p>"""
    score_attributes: NotRequired["capo_kendra.types.score_attributes.ScoreAttributes"]
    """<p>The confidence score bucket for a retrieved passage result. The confidence bucket provides a relative ranking that indicates how confident Amazon Kendra is that the response is relevant to the query.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RetrieveResultItem:
    out: RetrieveResultItem = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("DocumentId") is not None:
        out["document_id"] = data["DocumentId"]
    if data.get("DocumentTitle") is not None:
        out["document_title"] = data["DocumentTitle"]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("DocumentURI") is not None:
        out["document_uri"] = data["DocumentURI"]
    if data.get("DocumentAttributes") is not None:
        import capo_kendra.types.document_attribute_list

        out["document_attributes"] = (
            capo_kendra.types.document_attribute_list._deserialize_aws_json_1_1(
                data["DocumentAttributes"]
            )
        )
    if data.get("ScoreAttributes") is not None:
        import capo_kendra.types.score_attributes

        out["score_attributes"] = (
            capo_kendra.types.score_attributes._deserialize_aws_json_1_1(
                data["ScoreAttributes"]
            )
        )
    return out
