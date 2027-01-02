"""Generated from Smithy shape ``com.amazonaws.geoplaces#FoodTypeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.food_type

FoodTypeList: TypeAlias = list["capo_geo_places.types.food_type.FoodType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FoodTypeList:
    import capo_geo_places.types.food_type

    out: FoodTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.food_type._deserialize_json(item))
    return out


def _redact_sensitive(value: FoodTypeList) -> list[Any]:
    import capo_geo_places.types.food_type

    return [capo_geo_places.types.food_type._redact_sensitive(item) for item in value]
