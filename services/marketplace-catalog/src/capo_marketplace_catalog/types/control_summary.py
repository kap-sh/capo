"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ControlSummary``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_catalog.errors import DeserializationError
from capo_marketplace_catalog.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.listing_recommendations


class ControlSummaryListingRecommendationsMember(TypedDict, closed=True):
    ListingRecommendations: (
        "capo_marketplace_catalog.types.listing_recommendations.ListingRecommendations"
    )


ControlSummary: TypeAlias = (
    ControlSummaryListingRecommendationsMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ControlSummary:
    if data.get("ListingRecommendations") is not None:
        import capo_marketplace_catalog.types.listing_recommendations

        return {
            "ListingRecommendations": capo_marketplace_catalog.types.listing_recommendations._deserialize_json(
                data["ListingRecommendations"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ControlSummary: no recognized variant key")
