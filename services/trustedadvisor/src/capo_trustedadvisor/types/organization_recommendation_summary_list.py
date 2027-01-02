"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#OrganizationRecommendationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_trustedadvisor.types.organization_recommendation_summary

OrganizationRecommendationSummaryList: TypeAlias = list[
    "capo_trustedadvisor.types.organization_recommendation_summary.OrganizationRecommendationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OrganizationRecommendationSummaryList:
    import capo_trustedadvisor.types.organization_recommendation_summary

    out: OrganizationRecommendationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_trustedadvisor.types.organization_recommendation_summary._deserialize_json(
                item
            )
        )
    return out
