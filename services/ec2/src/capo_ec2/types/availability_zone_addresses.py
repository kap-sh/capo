"""Generated from Smithy shape ``com.amazonaws.ec2#AvailabilityZoneAddresses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_address

AvailabilityZoneAddresses: TypeAlias = list[
    "capo_ec2.types.availability_zone_address.AvailabilityZoneAddress"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AvailabilityZoneAddresses, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.availability_zone_address

        capo_ec2.types.availability_zone_address._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
