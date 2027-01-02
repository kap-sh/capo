"""Generated from Smithy shape ``com.amazonaws.geomaps#TravelModeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_maps.types.travel_mode

TravelModeList: TypeAlias = list["capo_geo_maps.types.travel_mode.TravelMode"]


# --- restJson1 ser/de ---
def _serialize_json(value: TravelModeList) -> list:
    import capo_geo_maps.types.travel_mode

    out: list = []
    for item in value:
        out.append(capo_geo_maps.types.travel_mode._serialize_json(item))
    return out
