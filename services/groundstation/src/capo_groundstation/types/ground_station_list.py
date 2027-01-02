"""Generated from Smithy shape ``com.amazonaws.groundstation#GroundStationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.ground_station_data

GroundStationList: TypeAlias = list[
    "capo_groundstation.types.ground_station_data.GroundStationData"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroundStationList:
    import capo_groundstation.types.ground_station_data

    out: GroundStationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_groundstation.types.ground_station_data._deserialize_json(item))
    return out
