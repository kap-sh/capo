"""Generated from Smithy shape ``com.amazonaws.deadline#FleetAmountCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.fleet_amount_capability

FleetAmountCapabilities: TypeAlias = list[
    "capo_deadline.types.fleet_amount_capability.FleetAmountCapability"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> FleetAmountCapabilities:
    import capo_deadline.types.fleet_amount_capability

    out: FleetAmountCapabilities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.fleet_amount_capability.deserialize_json(item))
    return out
