"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceBlockDeviceMappingSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.instance_block_device_mapping_specification

InstanceBlockDeviceMappingSpecificationList: TypeAlias = list[
    "capo_ec2.types.instance_block_device_mapping_specification.InstanceBlockDeviceMappingSpecification"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: InstanceBlockDeviceMappingSpecificationList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.instance_block_device_mapping_specification

        capo_ec2.types.instance_block_device_mapping_specification._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
