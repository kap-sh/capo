"""Generated from Smithy shape ``com.amazonaws.lightsail#AvailabilityZoneList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.availability_zone

AvailabilityZoneList: TypeAlias = list[
    "capo_lightsail.types.availability_zone.AvailabilityZone"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AvailabilityZoneList:
    import capo_lightsail.types.availability_zone

    out: AvailabilityZoneList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.availability_zone._deserialize_aws_json_1_1(item)
        )
    return out
