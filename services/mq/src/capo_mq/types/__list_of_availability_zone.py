"""Generated from Smithy shape ``com.amazonaws.mq#__listOfAvailabilityZone``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.availability_zone

__listOfAvailabilityZone: TypeAlias = list[
    "capo_mq.types.availability_zone.AvailabilityZone"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfAvailabilityZone:
    import capo_mq.types.availability_zone

    out: __listOfAvailabilityZone = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.availability_zone._deserialize_json(item))
    return out
