"""Generated from Smithy shape ``com.amazonaws.fsx#AllowedSvmIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_id

AllowedSvmIds: TypeAlias = list[
    "capo_fsx.types.storage_virtual_machine_id.StorageVirtualMachineId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AllowedSvmIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AllowedSvmIds:
    return [item for item in data if item is not None]
