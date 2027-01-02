"""Generated from Smithy shape ``com.amazonaws.backupgateway#VirtualMachines``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_gateway.types.virtual_machine

VirtualMachines: TypeAlias = list[
    "capo_backup_gateway.types.virtual_machine.VirtualMachine"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> VirtualMachines:
    import capo_backup_gateway.types.virtual_machine

    out: VirtualMachines = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_gateway.types.virtual_machine._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> VirtualMachines:
    import capo_backup_gateway.types.virtual_machine

    out: VirtualMachines = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup_gateway.types.virtual_machine._deserialize_cbor(item))
    return out
