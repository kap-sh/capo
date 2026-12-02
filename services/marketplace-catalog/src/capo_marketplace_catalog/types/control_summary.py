"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ControlSummary``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_catalog.errors import DeserializationError, SerializationError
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
def serialize_json(value: ControlSummary) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ControlSummary: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ListingRecommendations" in value:
        import capo_marketplace_catalog.types.listing_recommendations

        return {
            "ListingRecommendations": capo_marketplace_catalog.types.listing_recommendations.serialize_json(
                value["ListingRecommendations"]
            )
        }
    else:
        raise SerializationError("ControlSummary: no variant present")


def deserialize_json(data: dict) -> ControlSummary:
    if data.get("ListingRecommendations") is not None:
        import capo_marketplace_catalog.types.listing_recommendations

        return {
            "ListingRecommendations": capo_marketplace_catalog.types.listing_recommendations.deserialize_json(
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
