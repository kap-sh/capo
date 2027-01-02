"""Generated from Smithy shape ``com.amazonaws.deadline#FleetAttributeCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.fleet_attribute_capability

FleetAttributeCapabilities: TypeAlias = list[
    "capo_deadline.types.fleet_attribute_capability.FleetAttributeCapability"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FleetAttributeCapabilities:
    import capo_deadline.types.fleet_attribute_capability

    out: FleetAttributeCapabilities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_deadline.types.fleet_attribute_capability._deserialize_json(item)
        )
    return out
