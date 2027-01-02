"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListIdentityResolutionJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.identity_resolution_jobs_list
    import capo_customer_profiles.types.token


class ListIdentityResolutionJobsResponse(TypedDict, closed=True):
    identity_resolution_jobs_list: NotRequired[
        "capo_customer_profiles.types.identity_resolution_jobs_list.IdentityResolutionJobsList"
    ]
    """<p>A list of Identity Resolution Jobs.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIdentityResolutionJobsResponse:
    out: ListIdentityResolutionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityResolutionJobsList") is not None:
        import capo_customer_profiles.types.identity_resolution_jobs_list

        out["identity_resolution_jobs_list"] = (
            capo_customer_profiles.types.identity_resolution_jobs_list._deserialize_json(
                data["IdentityResolutionJobsList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
