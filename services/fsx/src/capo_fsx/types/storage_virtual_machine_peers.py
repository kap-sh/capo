"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_peer

StorageVirtualMachinePeers: TypeAlias = list[
    "capo_fsx.types.storage_virtual_machine_peer.StorageVirtualMachinePeer"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StorageVirtualMachinePeers) -> list:
    import capo_fsx.types.storage_virtual_machine_peer

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.storage_virtual_machine_peer.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> StorageVirtualMachinePeers:
    import capo_fsx.types.storage_virtual_machine_peer

    out: StorageVirtualMachinePeers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fsx.types.storage_virtual_machine_peer.deserialize_aws_json_1_1(item)
        )
    return out
