"""Generated from Smithy shape ``com.amazonaws.ec2#FleetBlockDeviceMappingRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.fleet_block_device_mapping_request

FleetBlockDeviceMappingRequestList: TypeAlias = list[
    "capo_ec2.types.fleet_block_device_mapping_request.FleetBlockDeviceMappingRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FleetBlockDeviceMappingRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.fleet_block_device_mapping_request

        capo_ec2.types.fleet_block_device_mapping_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
