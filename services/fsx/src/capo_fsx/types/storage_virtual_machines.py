"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachines``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine

StorageVirtualMachines: TypeAlias = list[
    "capo_fsx.types.storage_virtual_machine.StorageVirtualMachine"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StorageVirtualMachines:
    import capo_fsx.types.storage_virtual_machine

    out: StorageVirtualMachines = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fsx.types.storage_virtual_machine._deserialize_aws_json_1_1(item)
        )
    return out
