"""Generated from Smithy shape ``com.amazonaws.ivs#ListPlaybackRestrictionPoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.max_playback_restriction_policy_results
    import capo_ivs.types.pagination_token


class ListPlaybackRestrictionPoliciesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_ivs.types.pagination_token.PaginationToken"]
    """<p>The first policy to retrieve. This is used for pagination; see the <code>nextToken</code> response field.</p>"""
    max_results: NotRequired[
        "capo_ivs.types.max_playback_restriction_policy_results.MaxPlaybackRestrictionPolicyResults"
    ]
    """<p>Maximum number of policies to return. Default: 1.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListPlaybackRestrictionPoliciesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
