"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FeatureRecommendations``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.feature_recommendation_list


class FeatureRecommendations(TypedDict, closed=True):
    recommendations: "capo_marketplace_catalog.types.feature_recommendation_list.FeatureRecommendationList"
    """<p>The recommended features, in ranked order. The list has at most one entry for each feature and up to 5 entries.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FeatureRecommendations) -> dict:
    out: dict = {}
    import capo_marketplace_catalog.types.feature_recommendation_list

    out["Recommendations"] = (
        capo_marketplace_catalog.types.feature_recommendation_list.serialize_json(
            value["recommendations"]
        )
    )
    return out


def deserialize_json(data: dict) -> FeatureRecommendations:
    out: FeatureRecommendations = {}  # type: ignore[typeddict-item]
    if data.get("Recommendations") is not None:
        import capo_marketplace_catalog.types.feature_recommendation_list

        out["recommendations"] = (
            capo_marketplace_catalog.types.feature_recommendation_list.deserialize_json(
                data["Recommendations"]
            )
        )
    else:
        out["recommendations"] = []
    return out
