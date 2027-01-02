"""Generated from Smithy shape ``com.amazonaws.kendra#GetQuerySuggestionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.query_suggestions_id
    import capo_kendra.types.suggestion_list


class GetQuerySuggestionsResponse(TypedDict, closed=True):
    query_suggestions_id: NotRequired[
        "capo_kendra.types.query_suggestions_id.QuerySuggestionsId"
    ]
    """<p>The identifier for a list of query suggestions for an index.</p>"""
    suggestions: NotRequired["capo_kendra.types.suggestion_list.SuggestionList"]
    """<p>A list of query suggestions for an index.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetQuerySuggestionsResponse:
    out: GetQuerySuggestionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("QuerySuggestionsId") is not None:
        out["query_suggestions_id"] = data["QuerySuggestionsId"]
    if data.get("Suggestions") is not None:
        import capo_kendra.types.suggestion_list

        out["suggestions"] = (
            capo_kendra.types.suggestion_list._deserialize_aws_json_1_1(
                data["Suggestions"]
            )
        )
    return out
