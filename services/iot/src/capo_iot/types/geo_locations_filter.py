"""Generated from Smithy shape ``com.amazonaws.iot#GeoLocationsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.geo_location_target

GeoLocationsFilter: TypeAlias = list[
    "capo_iot.types.geo_location_target.GeoLocationTarget"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GeoLocationsFilter) -> list:
    import capo_iot.types.geo_location_target

    out: list = []
    for item in value:
        out.append(capo_iot.types.geo_location_target._serialize_json(item))
    return out


def _deserialize_json(data: list) -> GeoLocationsFilter:
    import capo_iot.types.geo_location_target

    out: GeoLocationsFilter = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.geo_location_target._deserialize_json(item))
    return out
