"""Generated from Smithy shape ``com.amazonaws.kendra#Suggestion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.result_id
    import capo_kendra.types.source_documents
    import capo_kendra.types.suggestion_value


class Suggestion(TypedDict, closed=True):
    id: NotRequired["capo_kendra.types.result_id.ResultId"]
    """<p>The UUID (universally unique identifier) of a single query suggestion.</p>"""
    value: NotRequired["capo_kendra.types.suggestion_value.SuggestionValue"]
    """<p>The value for the UUID (universally unique identifier) of a single query suggestion.</p> <p>The value is the text string of a suggestion.</p>"""
    source_documents: NotRequired["capo_kendra.types.source_documents.SourceDocuments"]
    """<p>The list of document IDs and their fields/attributes that are used for a single query suggestion, if document fields set to use for query suggestions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Suggestion:
    out: Suggestion = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Value") is not None:
        import capo_kendra.types.suggestion_value

        out["value"] = capo_kendra.types.suggestion_value._deserialize_aws_json_1_1(
            data["Value"]
        )
    if data.get("SourceDocuments") is not None:
        import capo_kendra.types.source_documents

        out["source_documents"] = (
            capo_kendra.types.source_documents._deserialize_aws_json_1_1(
                data["SourceDocuments"]
            )
        )
    return out
