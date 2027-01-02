"""Generated from Smithy shape ``com.amazonaws.opensearch#AvailabilityZoneInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.availability_zone_info

AvailabilityZoneInfoList: TypeAlias = list[
    "capo_opensearch.types.availability_zone_info.AvailabilityZoneInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AvailabilityZoneInfoList:
    import capo_opensearch.types.availability_zone_info

    out: AvailabilityZoneInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.availability_zone_info._deserialize_json(item))
    return out
