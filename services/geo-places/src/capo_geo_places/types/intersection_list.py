"""Generated from Smithy shape ``com.amazonaws.geoplaces#IntersectionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.intersection

IntersectionList: TypeAlias = list["capo_geo_places.types.intersection.Intersection"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntersectionList:
    import capo_geo_places.types.intersection

    out: IntersectionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.intersection._deserialize_json(item))
    return out


def _redact_sensitive(value: IntersectionList) -> list[Any]:
    import capo_geo_places.types.intersection

    return [
        capo_geo_places.types.intersection._redact_sensitive(item) for item in value
    ]
