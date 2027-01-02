"""Generated from Smithy shape ``com.amazonaws.ec2#ScheduledInstancesIpv6AddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.scheduled_instances_ipv6_address

ScheduledInstancesIpv6AddressList: TypeAlias = list[
    "capo_ec2.types.scheduled_instances_ipv6_address.ScheduledInstancesIpv6Address"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ScheduledInstancesIpv6AddressList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.scheduled_instances_ipv6_address

        capo_ec2.types.scheduled_instances_ipv6_address._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
