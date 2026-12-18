"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#ListOrganizationRecommendationResourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_trustedadvisor.types.account_id
    import capo_trustedadvisor.types.exclusion_status
    import capo_trustedadvisor.types.organization_recommendation_identifier
    import capo_trustedadvisor.types.resource_status


class ListOrganizationRecommendationResourcesRequest(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. </p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per page.</p>"""
    status: NotRequired["capo_trustedadvisor.types.resource_status.ResourceStatus"]
    """<p>The status of the resource</p>"""
    exclusion_status: NotRequired[
        "capo_trustedadvisor.types.exclusion_status.ExclusionStatus"
    ]
    """<p>The exclusion status of the resource</p>"""
    region_code: NotRequired["str"]
    """<p>The AWS Region code of the resource</p>"""
    organization_recommendation_identifier: "capo_trustedadvisor.types.organization_recommendation_identifier.OrganizationRecommendationIdentifier"
    """<p>The AWS Organization organization's Recommendation identifier</p>"""
    affected_account_id: NotRequired["capo_trustedadvisor.types.account_id.AccountId"]
    """<p>An account affected by this organization recommendation</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListOrganizationRecommendationResourcesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListOrganizationRecommendationResourcesRequest:
    out: ListOrganizationRecommendationResourcesRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("status") is not None:
        import capo_trustedadvisor.types.resource_status

        out["status"] = capo_trustedadvisor.types.resource_status.deserialize_json(
            data["status"]
        )
    if data.get("exclusionStatus") is not None:
        import capo_trustedadvisor.types.exclusion_status

        out["exclusion_status"] = (
            capo_trustedadvisor.types.exclusion_status.deserialize_json(
                data["exclusionStatus"]
            )
        )
    if data.get("regionCode") is not None:
        out["region_code"] = data["regionCode"]
    if data.get("organizationRecommendationIdentifier") is not None:
        out["organization_recommendation_identifier"] = data[
            "organizationRecommendationIdentifier"
        ]
    else:
        out["organization_recommendation_identifier"] = ""
    if data.get("affectedAccountId") is not None:
        out["affected_account_id"] = data["affectedAccountId"]
    return out
