"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetMatchesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.matches_list
    import capo_customer_profiles.types.matches_number
    import capo_customer_profiles.types.timestamp
    import capo_customer_profiles.types.token


class GetMatchesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    match_generation_date: NotRequired[
        "capo_customer_profiles.types.timestamp.timestamp"
    ]
    """<p>The timestamp this version of Match Result generated.</p>"""
    potential_matches: NotRequired[
        "capo_customer_profiles.types.matches_number.matchesNumber"
    ]
    """<p>The number of potential matches found.</p>"""
    matches: NotRequired["capo_customer_profiles.types.matches_list.MatchesList"]
    """<p>The list of matched profiles for this instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMatchesResponse:
    out: GetMatchesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MatchGenerationDate") is not None:
        import capo_customer_profiles.types.timestamp

        out["match_generation_date"] = (
            capo_customer_profiles.types.timestamp._deserialize_json(
                data["MatchGenerationDate"]
            )
        )
    if data.get("PotentialMatches") is not None:
        out["potential_matches"] = data["PotentialMatches"]
    if data.get("Matches") is not None:
        import capo_customer_profiles.types.matches_list

        out["matches"] = capo_customer_profiles.types.matches_list._deserialize_json(
            data["Matches"]
        )
    return out
