"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListRuleBasedMatchesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.match_id_list
    import capo_customer_profiles.types.token


class ListRuleBasedMatchesResponse(TypedDict, closed=True):
    match_ids: NotRequired["capo_customer_profiles.types.match_id_list.MatchIdList"]
    """<p>The list of <code>MatchIds</code> for the given domain.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token from the previous <code>ListRuleBasedMatches</code> API call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRuleBasedMatchesResponse:
    out: ListRuleBasedMatchesResponse = {}  # type: ignore[typeddict-item]
    if data.get("MatchIds") is not None:
        import capo_customer_profiles.types.match_id_list

        out["match_ids"] = capo_customer_profiles.types.match_id_list._deserialize_json(
            data["MatchIds"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
