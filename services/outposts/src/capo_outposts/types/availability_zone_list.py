"""Generated from Smithy shape ``com.amazonaws.outposts#AvailabilityZoneList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.availability_zone

AvailabilityZoneList: TypeAlias = list[
    "capo_outposts.types.availability_zone.AvailabilityZone"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AvailabilityZoneList) -> list:
    return list(value)
