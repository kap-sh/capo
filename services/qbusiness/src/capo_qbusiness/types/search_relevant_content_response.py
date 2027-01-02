"""Generated from Smithy shape ``com.amazonaws.qbusiness#SearchRelevantContentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.next_token
    import capo_qbusiness.types.relevant_content_list


class SearchRelevantContentResponse(TypedDict, closed=True):
    relevant_content: NotRequired[
        "capo_qbusiness.types.relevant_content_list.RelevantContentList"
    ]
    """<p>The list of relevant content items found.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next set of results, if there are any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchRelevantContentResponse:
    out: SearchRelevantContentResponse = {}  # type: ignore[typeddict-item]
    if data.get("relevantContent") is not None:
        import capo_qbusiness.types.relevant_content_list

        out["relevant_content"] = (
            capo_qbusiness.types.relevant_content_list._deserialize_json(
                data["relevantContent"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
