"""Generated from Smithy shape ``com.amazonaws.ec2#ScheduledInstancesBlockDeviceMappingSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.scheduled_instances_block_device_mapping

ScheduledInstancesBlockDeviceMappingSet: TypeAlias = list[
    "capo_ec2.types.scheduled_instances_block_device_mapping.ScheduledInstancesBlockDeviceMapping"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ScheduledInstancesBlockDeviceMappingSet,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.scheduled_instances_block_device_mapping

        capo_ec2.types.scheduled_instances_block_device_mapping._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
