"""Generated from Smithy shape ``com.amazonaws.ec2#FleetIdSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.fleet_id

FleetIdSet: TypeAlias = list["capo_ec2.types.fleet_id.FleetId"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FleetIdSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
