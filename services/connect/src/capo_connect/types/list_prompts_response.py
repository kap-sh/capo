"""Generated from Smithy shape ``com.amazonaws.connect#ListPromptsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.prompt_summary_list


class ListPromptsResponse(TypedDict, closed=True):
    prompt_summary_list: NotRequired[
        "capo_connect.types.prompt_summary_list.PromptSummaryList"
    ]
    """<p>Information about the prompts.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPromptsResponse:
    out: ListPromptsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PromptSummaryList") is not None:
        import capo_connect.types.prompt_summary_list

        out["prompt_summary_list"] = (
            capo_connect.types.prompt_summary_list._deserialize_json(
                data["PromptSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
