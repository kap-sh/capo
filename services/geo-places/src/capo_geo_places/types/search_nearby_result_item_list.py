"""Generated from Smithy shape ``com.amazonaws.geoplaces#SearchNearbyResultItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.search_nearby_result_item

SearchNearbyResultItemList: TypeAlias = list[
    "capo_geo_places.types.search_nearby_result_item.SearchNearbyResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SearchNearbyResultItemList:
    import capo_geo_places.types.search_nearby_result_item

    out: SearchNearbyResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_places.types.search_nearby_result_item._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: SearchNearbyResultItemList) -> list[Any]:
    import capo_geo_places.types.search_nearby_result_item

    return [
        capo_geo_places.types.search_nearby_result_item._redact_sensitive(item)
        for item in value
    ]
