"""Generated from Smithy shape ``com.amazonaws.opensearch#AvailabilityZoneList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.availability_zone

AvailabilityZoneList: TypeAlias = list[
    "capo_opensearch.types.availability_zone.AvailabilityZone"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AvailabilityZoneList:
    return [item for item in data if item is not None]
