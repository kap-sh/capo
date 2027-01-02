"""Generated from Smithy shape ``com.amazonaws.geoplaces#ReverseGeocodeResultItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.reverse_geocode_result_item

ReverseGeocodeResultItemList: TypeAlias = list[
    "capo_geo_places.types.reverse_geocode_result_item.ReverseGeocodeResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReverseGeocodeResultItemList:
    import capo_geo_places.types.reverse_geocode_result_item

    out: ReverseGeocodeResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_places.types.reverse_geocode_result_item._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: ReverseGeocodeResultItemList) -> list[Any]:
    import capo_geo_places.types.reverse_geocode_result_item

    return [
        capo_geo_places.types.reverse_geocode_result_item._redact_sensitive(item)
        for item in value
    ]
