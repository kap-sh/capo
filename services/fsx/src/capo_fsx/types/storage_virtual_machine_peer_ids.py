"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_peer_id

StorageVirtualMachinePeerIds: TypeAlias = list[
    "capo_fsx.types.storage_virtual_machine_peer_id.StorageVirtualMachinePeerId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StorageVirtualMachinePeerIds) -> list:
    return list(value)
