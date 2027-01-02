"""Generated from Smithy shape ``com.amazonaws.outposts#CityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.city

CityList: TypeAlias = list["capo_outposts.types.city.City"]


# --- restJson1 ser/de ---
def _serialize_json(value: CityList) -> list:
    return list(value)
