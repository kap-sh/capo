"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_peer_filter

StorageVirtualMachinePeerFilters: TypeAlias = list[
    "capo_fsx.types.storage_virtual_machine_peer_filter.StorageVirtualMachinePeerFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StorageVirtualMachinePeerFilters) -> list:
    import capo_fsx.types.storage_virtual_machine_peer_filter

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.storage_virtual_machine_peer_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
