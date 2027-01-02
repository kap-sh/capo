"""Generated from Smithy shape ``com.amazonaws.deadline#FleetMembers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.fleet_member

FleetMembers: TypeAlias = list["capo_deadline.types.fleet_member.FleetMember"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FleetMembers:
    import capo_deadline.types.fleet_member

    out: FleetMembers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.fleet_member._deserialize_json(item))
    return out
