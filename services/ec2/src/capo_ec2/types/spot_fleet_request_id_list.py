"""Generated from Smithy shape ``com.amazonaws.ec2#SpotFleetRequestIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.spot_fleet_request_id

SpotFleetRequestIdList: TypeAlias = list[
    "capo_ec2.types.spot_fleet_request_id.SpotFleetRequestId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SpotFleetRequestIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
