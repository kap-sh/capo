"""Generated from Smithy shape ``com.amazonaws.geoplaces#GeocodeResultItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.geocode_result_item

GeocodeResultItemList: TypeAlias = list[
    "capo_geo_places.types.geocode_result_item.GeocodeResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GeocodeResultItemList:
    import capo_geo_places.types.geocode_result_item

    out: GeocodeResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.geocode_result_item._deserialize_json(item))
    return out


def _redact_sensitive(value: GeocodeResultItemList) -> list[Any]:
    import capo_geo_places.types.geocode_result_item

    return [
        capo_geo_places.types.geocode_result_item._redact_sensitive(item)
        for item in value
    ]
