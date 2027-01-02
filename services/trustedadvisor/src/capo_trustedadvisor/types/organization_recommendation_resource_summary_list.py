"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#OrganizationRecommendationResourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_trustedadvisor.types.organization_recommendation_resource_summary

OrganizationRecommendationResourceSummaryList: TypeAlias = list[
    "capo_trustedadvisor.types.organization_recommendation_resource_summary.OrganizationRecommendationResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OrganizationRecommendationResourceSummaryList:
    import capo_trustedadvisor.types.organization_recommendation_resource_summary

    out: OrganizationRecommendationResourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_trustedadvisor.types.organization_recommendation_resource_summary._deserialize_json(
                item
            )
        )
    return out
