"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateStorageVirtualMachinePeerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.peer_svm_alias
    import capo_fsx.types.storage_virtual_machine_peer_applications
    import capo_fsx.types.storage_virtual_machine_peer_id
    import capo_fsx.types.storage_virtual_machine_peer_update_state


class UpdateStorageVirtualMachinePeerRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    storage_virtual_machine_peer_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_id.StorageVirtualMachinePeerId"
    ]
    """<p>The ID of the SVM peer that you want to update.</p>"""
    applications: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_applications.StorageVirtualMachinePeerApplications"
    ]
    """<p>Specifies the applications that the SVM peer relationship authorizes. The applications that you specify replace the existing applications.</p>"""
    peer_svm_alias: NotRequired["capo_fsx.types.peer_svm_alias.PeerSvmAlias"]
    """<p>Specifies the name that the local cluster uses to identify the peer SVM.</p>"""
    state: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_update_state.StorageVirtualMachinePeerUpdateState"
    ]
    """<p>Specifies the state to set for the SVM peer relationship:</p> <ul> <li> <p> <code>PEERED</code> – Accepts a pending peering request, or resumes a suspended SVM peer relationship.</p> </li> <li> <p> <code>SUSPENDED</code> – Suspends the SVM peer relationship.</p> </li> <li> <p> <code>REJECTED</code> – Rejects a pending peering request.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateStorageVirtualMachinePeerRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "storage_virtual_machine_peer_id" in value:
        out["StorageVirtualMachinePeerId"] = value["storage_virtual_machine_peer_id"]
    if "applications" in value:
        import capo_fsx.types.storage_virtual_machine_peer_applications

        out["Applications"] = (
            capo_fsx.types.storage_virtual_machine_peer_applications.serialize_aws_json_1_1(
                value["applications"]
            )
        )
    if "peer_svm_alias" in value:
        out["PeerSvmAlias"] = value["peer_svm_alias"]
    if "state" in value:
        import capo_fsx.types.storage_virtual_machine_peer_update_state

        out["State"] = (
            capo_fsx.types.storage_virtual_machine_peer_update_state.serialize_aws_json_1_1(
                value["state"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateStorageVirtualMachinePeerRequest:
    out: UpdateStorageVirtualMachinePeerRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("StorageVirtualMachinePeerId") is not None:
        out["storage_virtual_machine_peer_id"] = data["StorageVirtualMachinePeerId"]
    if data.get("Applications") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_applications

        out["applications"] = (
            capo_fsx.types.storage_virtual_machine_peer_applications.deserialize_aws_json_1_1(
                data["Applications"]
            )
        )
    if data.get("PeerSvmAlias") is not None:
        out["peer_svm_alias"] = data["PeerSvmAlias"]
    if data.get("State") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_update_state

        out["state"] = (
            capo_fsx.types.storage_virtual_machine_peer_update_state.deserialize_aws_json_1_1(
                data["State"]
            )
        )
    return out
