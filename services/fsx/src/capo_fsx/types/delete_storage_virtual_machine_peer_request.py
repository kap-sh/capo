"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteStorageVirtualMachinePeerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.storage_virtual_machine_peer_id


class DeleteStorageVirtualMachinePeerRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    storage_virtual_machine_peer_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_id.StorageVirtualMachinePeerId"
    ]
    """<p>The ID of the SVM peer that you are deleting.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteStorageVirtualMachinePeerRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "storage_virtual_machine_peer_id" in value:
        out["StorageVirtualMachinePeerId"] = value["storage_virtual_machine_peer_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteStorageVirtualMachinePeerRequest:
    out: DeleteStorageVirtualMachinePeerRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("StorageVirtualMachinePeerId") is not None:
        out["storage_virtual_machine_peer_id"] = data["StorageVirtualMachinePeerId"]
    return out
