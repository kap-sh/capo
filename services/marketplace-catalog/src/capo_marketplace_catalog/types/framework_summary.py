"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FrameworkSummary``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_catalog.errors import DeserializationError
from capo_marketplace_catalog.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.ami_security_summary
    import capo_marketplace_catalog.types.container_security_summary
    import capo_marketplace_catalog.types.listing_quality_summary
    import capo_marketplace_catalog.types.listing_recommendations_summary


class FrameworkSummaryAMISecuritySummaryMember(TypedDict, closed=True):
    AMISecuritySummary: (
        "capo_marketplace_catalog.types.ami_security_summary.AMISecuritySummary"
    )


class FrameworkSummaryContainerSecuritySummaryMember(TypedDict, closed=True):
    ContainerSecuritySummary: "capo_marketplace_catalog.types.container_security_summary.ContainerSecuritySummary"


class FrameworkSummaryListingQualitySummaryMember(TypedDict, closed=True):
    ListingQualitySummary: (
        "capo_marketplace_catalog.types.listing_quality_summary.ListingQualitySummary"
    )


class FrameworkSummaryListingRecommendationsSummaryMember(TypedDict, closed=True):
    ListingRecommendationsSummary: "capo_marketplace_catalog.types.listing_recommendations_summary.ListingRecommendationsSummary"


FrameworkSummary: TypeAlias = (
    FrameworkSummaryAMISecuritySummaryMember
    | FrameworkSummaryContainerSecuritySummaryMember
    | FrameworkSummaryListingQualitySummaryMember
    | FrameworkSummaryListingRecommendationsSummaryMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FrameworkSummary:
    if data.get("AMISecuritySummary") is not None:
        import capo_marketplace_catalog.types.ami_security_summary

        return {
            "AMISecuritySummary": capo_marketplace_catalog.types.ami_security_summary._deserialize_json(
                data["AMISecuritySummary"]
            )
        }
    elif data.get("ContainerSecuritySummary") is not None:
        import capo_marketplace_catalog.types.container_security_summary

        return {
            "ContainerSecuritySummary": capo_marketplace_catalog.types.container_security_summary._deserialize_json(
                data["ContainerSecuritySummary"]
            )
        }
    elif data.get("ListingQualitySummary") is not None:
        import capo_marketplace_catalog.types.listing_quality_summary

        return {
            "ListingQualitySummary": capo_marketplace_catalog.types.listing_quality_summary._deserialize_json(
                data["ListingQualitySummary"]
            )
        }
    elif data.get("ListingRecommendationsSummary") is not None:
        import capo_marketplace_catalog.types.listing_recommendations_summary

        return {
            "ListingRecommendationsSummary": capo_marketplace_catalog.types.listing_recommendations_summary._deserialize_json(
                data["ListingRecommendationsSummary"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FrameworkSummary: no recognized variant key")
