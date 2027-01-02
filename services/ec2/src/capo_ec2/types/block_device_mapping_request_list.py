"""Generated from Smithy shape ``com.amazonaws.ec2#BlockDeviceMappingRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.block_device_mapping

BlockDeviceMappingRequestList: TypeAlias = list[
    "capo_ec2.types.block_device_mapping.BlockDeviceMapping"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: BlockDeviceMappingRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.block_device_mapping

        capo_ec2.types.block_device_mapping._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
