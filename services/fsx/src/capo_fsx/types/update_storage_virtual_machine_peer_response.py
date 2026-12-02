"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateStorageVirtualMachinePeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_peer


class UpdateStorageVirtualMachinePeerResponse(TypedDict, closed=True):
    storage_virtual_machine_peer: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer.StorageVirtualMachinePeer"
    ]
    """<p>A description of the SVM peer that was just updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateStorageVirtualMachinePeerResponse) -> dict:
    out: dict = {}
    if "storage_virtual_machine_peer" in value:
        import capo_fsx.types.storage_virtual_machine_peer

        out["StorageVirtualMachinePeer"] = (
            capo_fsx.types.storage_virtual_machine_peer.serialize_aws_json_1_1(
                value["storage_virtual_machine_peer"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateStorageVirtualMachinePeerResponse:
    out: UpdateStorageVirtualMachinePeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageVirtualMachinePeer") is not None:
        import capo_fsx.types.storage_virtual_machine_peer

        out["storage_virtual_machine_peer"] = (
            capo_fsx.types.storage_virtual_machine_peer.deserialize_aws_json_1_1(
                data["StorageVirtualMachinePeer"]
            )
        )
    return out
