"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateStorageVirtualMachineResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine


class UpdateStorageVirtualMachineResponse(TypedDict, closed=True):
    storage_virtual_machine: NotRequired[
        "capo_fsx.types.storage_virtual_machine.StorageVirtualMachine"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateStorageVirtualMachineResponse:
    out: UpdateStorageVirtualMachineResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageVirtualMachine") is not None:
        import capo_fsx.types.storage_virtual_machine

        out["storage_virtual_machine"] = (
            capo_fsx.types.storage_virtual_machine._deserialize_aws_json_1_1(
                data["StorageVirtualMachine"]
            )
        )
    return out
