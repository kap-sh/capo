"""Generated from Smithy shape ``com.amazonaws.ec2#PrivateIpAddressConfigSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.scheduled_instances_private_ip_address_config

PrivateIpAddressConfigSet: TypeAlias = list[
    "capo_ec2.types.scheduled_instances_private_ip_address_config.ScheduledInstancesPrivateIpAddressConfig"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PrivateIpAddressConfigSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.scheduled_instances_private_ip_address_config

        capo_ec2.types.scheduled_instances_private_ip_address_config._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
