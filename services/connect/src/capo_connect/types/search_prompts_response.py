"""Generated from Smithy shape ``com.amazonaws.connect#SearchPromptsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token2500
    import capo_connect.types.prompt_list


class SearchPromptsResponse(TypedDict, closed=True):
    prompts: NotRequired["capo_connect.types.prompt_list.PromptList"]
    """<p>Information about the prompts.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of quick connects which matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchPromptsResponse:
    out: SearchPromptsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Prompts") is not None:
        import capo_connect.types.prompt_list

        out["prompts"] = capo_connect.types.prompt_list._deserialize_json(
            data["Prompts"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
