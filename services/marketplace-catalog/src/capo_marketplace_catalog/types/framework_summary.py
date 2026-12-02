"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FrameworkSummary``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_catalog.errors import DeserializationError, SerializationError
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
def serialize_json(value: FrameworkSummary) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FrameworkSummary: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "AMISecuritySummary" in value:
        import capo_marketplace_catalog.types.ami_security_summary

        return {
            "AMISecuritySummary": capo_marketplace_catalog.types.ami_security_summary.serialize_json(
                value["AMISecuritySummary"]
            )
        }
    elif "ContainerSecuritySummary" in value:
        import capo_marketplace_catalog.types.container_security_summary

        return {
            "ContainerSecuritySummary": capo_marketplace_catalog.types.container_security_summary.serialize_json(
                value["ContainerSecuritySummary"]
            )
        }
    elif "ListingQualitySummary" in value:
        import capo_marketplace_catalog.types.listing_quality_summary

        return {
            "ListingQualitySummary": capo_marketplace_catalog.types.listing_quality_summary.serialize_json(
                value["ListingQualitySummary"]
            )
        }
    elif "ListingRecommendationsSummary" in value:
        import capo_marketplace_catalog.types.listing_recommendations_summary

        return {
            "ListingRecommendationsSummary": capo_marketplace_catalog.types.listing_recommendations_summary.serialize_json(
                value["ListingRecommendationsSummary"]
            )
        }
    else:
        raise SerializationError("FrameworkSummary: no variant present")


def deserialize_json(data: dict) -> FrameworkSummary:
    if data.get("AMISecuritySummary") is not None:
        import capo_marketplace_catalog.types.ami_security_summary

        return {
            "AMISecuritySummary": capo_marketplace_catalog.types.ami_security_summary.deserialize_json(
                data["AMISecuritySummary"]
            )
        }
    elif data.get("ContainerSecuritySummary") is not None:
        import capo_marketplace_catalog.types.container_security_summary

        return {
            "ContainerSecuritySummary": capo_marketplace_catalog.types.container_security_summary.deserialize_json(
                data["ContainerSecuritySummary"]
            )
        }
    elif data.get("ListingQualitySummary") is not None:
        import capo_marketplace_catalog.types.listing_quality_summary

        return {
            "ListingQualitySummary": capo_marketplace_catalog.types.listing_quality_summary.deserialize_json(
                data["ListingQualitySummary"]
            )
        }
    elif data.get("ListingRecommendationsSummary") is not None:
        import capo_marketplace_catalog.types.listing_recommendations_summary

        return {
            "ListingRecommendationsSummary": capo_marketplace_catalog.types.listing_recommendations_summary.deserialize_json(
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
