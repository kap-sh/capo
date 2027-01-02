"""Generated from Smithy shape ``com.amazonaws.geoplaces#RelatedPlaceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.related_place

RelatedPlaceList: TypeAlias = list["capo_geo_places.types.related_place.RelatedPlace"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RelatedPlaceList:
    import capo_geo_places.types.related_place

    out: RelatedPlaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.related_place._deserialize_json(item))
    return out


def _redact_sensitive(value: RelatedPlaceList) -> list[Any]:
    import capo_geo_places.types.related_place

    return [
        capo_geo_places.types.related_place._redact_sensitive(item) for item in value
    ]
