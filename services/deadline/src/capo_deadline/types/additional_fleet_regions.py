"""Generated from Smithy shape ``com.amazonaws.deadline#AdditionalFleetRegions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.region_configuration

AdditionalFleetRegions: TypeAlias = list[
    "capo_deadline.types.region_configuration.RegionConfiguration"
]


# --- restJson1 ser/de ---
def serialize_json(value: AdditionalFleetRegions) -> list:
    import capo_deadline.types.region_configuration

    out: list = []
    for item in value:
        out.append(capo_deadline.types.region_configuration.serialize_json(item))
    return out


def deserialize_json(data: list) -> AdditionalFleetRegions:
    import capo_deadline.types.region_configuration

    out: AdditionalFleetRegions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.region_configuration.deserialize_json(item))
    return out
