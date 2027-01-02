"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#LocalTimeZoneDetection``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.local_time_zone_detection_type

LocalTimeZoneDetection: TypeAlias = list[
    "capo_connectcampaignsv2.types.local_time_zone_detection_type.LocalTimeZoneDetectionType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LocalTimeZoneDetection) -> list:
    return list(value)


def _deserialize_json(data: list) -> LocalTimeZoneDetection:
    return [item for item in data if item is not None]
