"""Generated from Smithy shape ``com.amazonaws.xray#TraceAvailabilityZones``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.availability_zone_detail

TraceAvailabilityZones: TypeAlias = list[
    "capo_xray.types.availability_zone_detail.AvailabilityZoneDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TraceAvailabilityZones:
    import capo_xray.types.availability_zone_detail

    out: TraceAvailabilityZones = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.availability_zone_detail._deserialize_json(item))
    return out
