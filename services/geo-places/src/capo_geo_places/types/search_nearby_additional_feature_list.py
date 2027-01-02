"""Generated from Smithy shape ``com.amazonaws.geoplaces#SearchNearbyAdditionalFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.search_nearby_additional_feature

SearchNearbyAdditionalFeatureList: TypeAlias = list[
    "capo_geo_places.types.search_nearby_additional_feature.SearchNearbyAdditionalFeature"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchNearbyAdditionalFeatureList) -> list:
    import capo_geo_places.types.search_nearby_additional_feature

    out: list = []
    for item in value:
        out.append(
            capo_geo_places.types.search_nearby_additional_feature._serialize_json(item)
        )
    return out
