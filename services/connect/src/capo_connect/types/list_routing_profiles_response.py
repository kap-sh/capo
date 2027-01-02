"""Generated from Smithy shape ``com.amazonaws.connect#ListRoutingProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.routing_profile_summary_list


class ListRoutingProfilesResponse(TypedDict, closed=True):
    routing_profile_summary_list: NotRequired[
        "capo_connect.types.routing_profile_summary_list.RoutingProfileSummaryList"
    ]
    """<p>Information about the routing profiles.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRoutingProfilesResponse:
    out: ListRoutingProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoutingProfileSummaryList") is not None:
        import capo_connect.types.routing_profile_summary_list

        out["routing_profile_summary_list"] = (
            capo_connect.types.routing_profile_summary_list._deserialize_json(
                data["RoutingProfileSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
