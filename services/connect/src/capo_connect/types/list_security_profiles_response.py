"""Generated from Smithy shape ``com.amazonaws.connect#ListSecurityProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.security_profile_summary_list


class ListSecurityProfilesResponse(TypedDict, closed=True):
    security_profile_summary_list: NotRequired[
        "capo_connect.types.security_profile_summary_list.SecurityProfileSummaryList"
    ]
    """<p>Information about the security profiles.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSecurityProfilesResponse:
    out: ListSecurityProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecurityProfileSummaryList") is not None:
        import capo_connect.types.security_profile_summary_list

        out["security_profile_summary_list"] = (
            capo_connect.types.security_profile_summary_list._deserialize_json(
                data["SecurityProfileSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
