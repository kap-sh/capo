"""Generated from Smithy shape ``com.amazonaws.connect#SearchVocabulariesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.vocabulary_next_token
    import capo_connect.types.vocabulary_summary_list


class SearchVocabulariesResponse(TypedDict, closed=True):
    vocabulary_summary_list: NotRequired[
        "capo_connect.types.vocabulary_summary_list.VocabularySummaryList"
    ]
    """<p>The list of the available custom vocabularies.</p>"""
    next_token: NotRequired[
        "capo_connect.types.vocabulary_next_token.VocabularyNextToken"
    ]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchVocabulariesResponse:
    out: SearchVocabulariesResponse = {}  # type: ignore[typeddict-item]
    if data.get("VocabularySummaryList") is not None:
        import capo_connect.types.vocabulary_summary_list

        out["vocabulary_summary_list"] = (
            capo_connect.types.vocabulary_summary_list._deserialize_json(
                data["VocabularySummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
