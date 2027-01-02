"""Generated from Smithy shape ``com.amazonaws.geoplaces#IntersectionStreetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.intersection_street

IntersectionStreetList: TypeAlias = list[
    "capo_geo_places.types.intersection_street.IntersectionStreet"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntersectionStreetList:
    return [item for item in data if item is not None]
