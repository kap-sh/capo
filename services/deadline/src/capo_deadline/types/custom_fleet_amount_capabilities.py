"""Generated from Smithy shape ``com.amazonaws.deadline#CustomFleetAmountCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.fleet_amount_capability

CustomFleetAmountCapabilities: TypeAlias = list[
    "capo_deadline.types.fleet_amount_capability.FleetAmountCapability"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomFleetAmountCapabilities) -> list:
    import capo_deadline.types.fleet_amount_capability

    out: list = []
    for item in value:
        out.append(capo_deadline.types.fleet_amount_capability._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CustomFleetAmountCapabilities:
    import capo_deadline.types.fleet_amount_capability

    out: CustomFleetAmountCapabilities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.fleet_amount_capability._deserialize_json(item))
    return out
