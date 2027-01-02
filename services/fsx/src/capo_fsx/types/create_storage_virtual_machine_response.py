"""Generated from Smithy shape ``com.amazonaws.fsx#CreateStorageVirtualMachineResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine


class CreateStorageVirtualMachineResponse(TypedDict, closed=True):
    storage_virtual_machine: NotRequired[
        "capo_fsx.types.storage_virtual_machine.StorageVirtualMachine"
    ]
    """<p>Returned after a successful <code>CreateStorageVirtualMachine</code> operation; describes the SVM just created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateStorageVirtualMachineResponse:
    out: CreateStorageVirtualMachineResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageVirtualMachine") is not None:
        import capo_fsx.types.storage_virtual_machine

        out["storage_virtual_machine"] = (
            capo_fsx.types.storage_virtual_machine._deserialize_aws_json_1_1(
                data["StorageVirtualMachine"]
            )
        )
    return out
