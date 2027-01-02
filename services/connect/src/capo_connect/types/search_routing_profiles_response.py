"""Generated from Smithy shape ``com.amazonaws.connect#SearchRoutingProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token2500
    import capo_connect.types.routing_profile_list


class SearchRoutingProfilesResponse(TypedDict, closed=True):
    routing_profiles: NotRequired[
        "capo_connect.types.routing_profile_list.RoutingProfileList"
    ]
    """<p>Information about the routing profiles.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of routing profiles which matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchRoutingProfilesResponse:
    out: SearchRoutingProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoutingProfiles") is not None:
        import capo_connect.types.routing_profile_list

        out["routing_profiles"] = (
            capo_connect.types.routing_profile_list._deserialize_json(
                data["RoutingProfiles"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
