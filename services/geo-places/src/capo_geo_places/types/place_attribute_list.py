"""Generated from Smithy shape ``com.amazonaws.geoplaces#PlaceAttributeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.place_attribute

PlaceAttributeList: TypeAlias = list[
    "capo_geo_places.types.place_attribute.PlaceAttribute"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PlaceAttributeList:
    import capo_geo_places.types.place_attribute

    out: PlaceAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.place_attribute._deserialize_json(item))
    return out


def _redact_sensitive(value: PlaceAttributeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
