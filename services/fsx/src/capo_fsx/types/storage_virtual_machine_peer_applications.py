"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerApplications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_peer_application

StorageVirtualMachinePeerApplications: TypeAlias = list[
    "capo_fsx.types.storage_virtual_machine_peer_application.StorageVirtualMachinePeerApplication"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StorageVirtualMachinePeerApplications) -> list:
    import capo_fsx.types.storage_virtual_machine_peer_application

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.storage_virtual_machine_peer_application._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> StorageVirtualMachinePeerApplications:
    import capo_fsx.types.storage_virtual_machine_peer_application

    out: StorageVirtualMachinePeerApplications = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fsx.types.storage_virtual_machine_peer_application._deserialize_aws_json_1_1(
                item
            )
        )
    return out
