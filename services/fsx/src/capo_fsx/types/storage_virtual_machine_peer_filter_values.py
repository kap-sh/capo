"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_peer_filter_value

StorageVirtualMachinePeerFilterValues: TypeAlias = list[
    "capo_fsx.types.storage_virtual_machine_peer_filter_value.StorageVirtualMachinePeerFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StorageVirtualMachinePeerFilterValues) -> list:
    return list(value)
