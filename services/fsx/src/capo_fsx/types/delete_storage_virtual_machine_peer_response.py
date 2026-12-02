"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteStorageVirtualMachinePeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_peer_id
    import capo_fsx.types.storage_virtual_machine_peer_lifecycle


class DeleteStorageVirtualMachinePeerResponse(TypedDict, closed=True):
    storage_virtual_machine_peer_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_id.StorageVirtualMachinePeerId"
    ]
    """<p>The ID of the SVM peer that's being deleted.</p>"""
    lifecycle: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_lifecycle.StorageVirtualMachinePeerLifecycle"
    ]
    """<p>The lifecycle state of the SVM peer being deleted. If the <code>DeleteStorageVirtualMachinePeer</code> operation is successful, this value is <code>DELETING</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteStorageVirtualMachinePeerResponse) -> dict:
    out: dict = {}
    if "storage_virtual_machine_peer_id" in value:
        out["StorageVirtualMachinePeerId"] = value["storage_virtual_machine_peer_id"]
    if "lifecycle" in value:
        import capo_fsx.types.storage_virtual_machine_peer_lifecycle

        out["Lifecycle"] = (
            capo_fsx.types.storage_virtual_machine_peer_lifecycle.serialize_aws_json_1_1(
                value["lifecycle"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteStorageVirtualMachinePeerResponse:
    out: DeleteStorageVirtualMachinePeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageVirtualMachinePeerId") is not None:
        out["storage_virtual_machine_peer_id"] = data["StorageVirtualMachinePeerId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.storage_virtual_machine_peer_lifecycle.deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    return out
