"""Generated from Smithy shape ``com.amazonaws.geoplaces#GeocodeAdditionalFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.geocode_additional_feature

GeocodeAdditionalFeatureList: TypeAlias = list[
    "capo_geo_places.types.geocode_additional_feature.GeocodeAdditionalFeature"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GeocodeAdditionalFeatureList) -> list:
    import capo_geo_places.types.geocode_additional_feature

    out: list = []
    for item in value:
        out.append(
            capo_geo_places.types.geocode_additional_feature._serialize_json(item)
        )
    return out
