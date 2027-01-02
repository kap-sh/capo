"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteStorageVirtualMachineResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_id
    import capo_fsx.types.storage_virtual_machine_lifecycle


class DeleteStorageVirtualMachineResponse(TypedDict, closed=True):
    storage_virtual_machine_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_id.StorageVirtualMachineId"
    ]
    """<p>The ID of the SVM Amazon FSx is deleting.</p>"""
    lifecycle: NotRequired[
        "capo_fsx.types.storage_virtual_machine_lifecycle.StorageVirtualMachineLifecycle"
    ]
    """<p>Describes the lifecycle state of the SVM being deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteStorageVirtualMachineResponse:
    out: DeleteStorageVirtualMachineResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageVirtualMachineId") is not None:
        out["storage_virtual_machine_id"] = data["StorageVirtualMachineId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.storage_virtual_machine_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.storage_virtual_machine_lifecycle._deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    return out
