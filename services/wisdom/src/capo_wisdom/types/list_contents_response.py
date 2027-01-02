"""Generated from Smithy shape ``com.amazonaws.wisdom#ListContentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.content_summary_list
    import capo_wisdom.types.next_token


class ListContentsResponse(TypedDict, closed=True):
    content_summaries: "capo_wisdom.types.content_summary_list.ContentSummaryList"
    """<p>Information about the content.</p>"""
    next_token: NotRequired["capo_wisdom.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListContentsResponse:
    out: ListContentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("contentSummaries") is not None:
        import capo_wisdom.types.content_summary_list

        out["content_summaries"] = (
            capo_wisdom.types.content_summary_list._deserialize_json(
                data["contentSummaries"]
            )
        )
    else:
        out["content_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
