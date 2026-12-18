"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#ListOrganizationRecommendationAccountsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_trustedadvisor.types.account_id
    import capo_trustedadvisor.types.organization_recommendation_identifier


class ListOrganizationRecommendationAccountsRequest(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. </p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per page.</p>"""
    organization_recommendation_identifier: "capo_trustedadvisor.types.organization_recommendation_identifier.OrganizationRecommendationIdentifier"
    """<p>The Recommendation identifier</p>"""
    affected_account_id: NotRequired["capo_trustedadvisor.types.account_id.AccountId"]
    """<p>An account affected by this organization recommendation</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListOrganizationRecommendationAccountsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListOrganizationRecommendationAccountsRequest:
    out: ListOrganizationRecommendationAccountsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("organizationRecommendationIdentifier") is not None:
        out["organization_recommendation_identifier"] = data[
            "organizationRecommendationIdentifier"
        ]
    else:
        out["organization_recommendation_identifier"] = ""
    if data.get("affectedAccountId") is not None:
        out["affected_account_id"] = data["affectedAccountId"]
    return out
