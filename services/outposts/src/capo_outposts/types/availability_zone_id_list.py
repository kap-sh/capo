"""Generated from Smithy shape ``com.amazonaws.outposts#AvailabilityZoneIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.availability_zone_id

AvailabilityZoneIdList: TypeAlias = list[
    "capo_outposts.types.availability_zone_id.AvailabilityZoneId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AvailabilityZoneIdList) -> list:
    return list(value)
