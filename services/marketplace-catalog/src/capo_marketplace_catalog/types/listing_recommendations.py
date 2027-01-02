"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListingRecommendations``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_catalog.errors import DeserializationError
from capo_marketplace_catalog.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.feature_recommendations
    import capo_marketplace_catalog.types.product_content_recommendations
    import capo_marketplace_catalog.types.solution_content_recommendations


class ListingRecommendationsProductContentRecommendationsMember(TypedDict, closed=True):
    ProductContentRecommendations: "capo_marketplace_catalog.types.product_content_recommendations.ProductContentRecommendations"


class ListingRecommendationsSolutionContentRecommendationsMember(
    TypedDict, closed=True
):
    SolutionContentRecommendations: "capo_marketplace_catalog.types.solution_content_recommendations.SolutionContentRecommendations"


class ListingRecommendationsFeatureRecommendationsMember(TypedDict, closed=True):
    FeatureRecommendations: (
        "capo_marketplace_catalog.types.feature_recommendations.FeatureRecommendations"
    )


ListingRecommendations: TypeAlias = (
    ListingRecommendationsProductContentRecommendationsMember
    | ListingRecommendationsSolutionContentRecommendationsMember
    | ListingRecommendationsFeatureRecommendationsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListingRecommendations:
    if data.get("ProductContentRecommendations") is not None:
        import capo_marketplace_catalog.types.product_content_recommendations

        return {
            "ProductContentRecommendations": capo_marketplace_catalog.types.product_content_recommendations._deserialize_json(
                data["ProductContentRecommendations"]
            )
        }
    elif data.get("SolutionContentRecommendations") is not None:
        import capo_marketplace_catalog.types.solution_content_recommendations

        return {
            "SolutionContentRecommendations": capo_marketplace_catalog.types.solution_content_recommendations._deserialize_json(
                data["SolutionContentRecommendations"]
            )
        }
    elif data.get("FeatureRecommendations") is not None:
        import capo_marketplace_catalog.types.feature_recommendations

        return {
            "FeatureRecommendations": capo_marketplace_catalog.types.feature_recommendations._deserialize_json(
                data["FeatureRecommendations"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ListingRecommendations: no recognized variant key")
