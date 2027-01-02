"""Generated from Smithy shape ``com.amazonaws.ec2#ScheduledInstancesNetworkInterfaceSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.scheduled_instances_network_interface

ScheduledInstancesNetworkInterfaceSet: TypeAlias = list[
    "capo_ec2.types.scheduled_instances_network_interface.ScheduledInstancesNetworkInterface"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ScheduledInstancesNetworkInterfaceSet,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.scheduled_instances_network_interface

        capo_ec2.types.scheduled_instances_network_interface._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
