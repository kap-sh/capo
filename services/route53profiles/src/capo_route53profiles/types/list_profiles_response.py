"""Generated from Smithy shape ``com.amazonaws.route53profiles#ListProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.next_token
    import capo_route53profiles.types.profile_summary_list


class ListProfilesResponse(TypedDict, closed=True):
    profile_summaries: NotRequired[
        "capo_route53profiles.types.profile_summary_list.ProfileSummaryList"
    ]
    """<p> Summary information about the Profiles. </p>"""
    next_token: NotRequired["capo_route53profiles.types.next_token.NextToken"]
    """<p> If more than <code>MaxResults</code> resource associations match the specified criteria, you can submit another <code>ListProfiles</code> request to get the next group of results. In the next request, specify the value of <code>NextToken</code> from the previous response. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfilesResponse:
    out: ListProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProfileSummaries") is not None:
        import capo_route53profiles.types.profile_summary_list

        out["profile_summaries"] = (
            capo_route53profiles.types.profile_summary_list._deserialize_json(
                data["ProfileSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
