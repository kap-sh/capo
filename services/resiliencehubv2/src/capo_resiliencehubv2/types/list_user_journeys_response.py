"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListUserJourneysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.user_journey_summary_list


class ListUserJourneysResponse(TypedDict, closed=True):
    user_journey_summaries: (
        "capo_resiliencehubv2.types.user_journey_summary_list.UserJourneySummaryList"
    )
    """<p>The list of user journey summaries.</p>"""
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUserJourneysResponse:
    out: ListUserJourneysResponse = {}  # type: ignore[typeddict-item]
    if data.get("userJourneySummaries") is not None:
        import capo_resiliencehubv2.types.user_journey_summary_list

        out["user_journey_summaries"] = (
            capo_resiliencehubv2.types.user_journey_summary_list._deserialize_json(
                data["userJourneySummaries"]
            )
        )
    else:
        out["user_journey_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
