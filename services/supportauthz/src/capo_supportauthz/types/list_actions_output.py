"""Generated from Smithy shape ``com.amazonaws.supportauthz#ListActionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supportauthz.types.action_summaries
    import capo_supportauthz.types.next_token


class ListActionsOutput(TypedDict, closed=True):
    action_summaries: "capo_supportauthz.types.action_summaries.ActionSummaries"
    """<p>The list of support actions.</p>"""
    next_token: NotRequired["capo_supportauthz.types.next_token.NextToken"]
    """<p>The token for the next page of results, or null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListActionsOutput:
    out: ListActionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("actionSummaries") is not None:
        import capo_supportauthz.types.action_summaries

        out["action_summaries"] = (
            capo_supportauthz.types.action_summaries._deserialize_json(
                data["actionSummaries"]
            )
        )
    else:
        out["action_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
