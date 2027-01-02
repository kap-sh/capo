"""Generated from Smithy shape ``com.amazonaws.geoplaces#ReverseGeocodeFilterPlaceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.reverse_geocode_filter_place_type

ReverseGeocodeFilterPlaceTypeList: TypeAlias = list[
    "capo_geo_places.types.reverse_geocode_filter_place_type.ReverseGeocodeFilterPlaceType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReverseGeocodeFilterPlaceTypeList) -> list:
    import capo_geo_places.types.reverse_geocode_filter_place_type

    out: list = []
    for item in value:
        out.append(
            capo_geo_places.types.reverse_geocode_filter_place_type._serialize_json(
                item
            )
        )
    return out
