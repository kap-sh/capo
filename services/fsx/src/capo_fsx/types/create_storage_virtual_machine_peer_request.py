"""Generated from Smithy shape ``com.amazonaws.fsx#CreateStorageVirtualMachinePeerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.peer_cluster_name
    import capo_fsx.types.peer_svm_alias
    import capo_fsx.types.peer_svm_name
    import capo_fsx.types.storage_virtual_machine_id
    import capo_fsx.types.storage_virtual_machine_peer_applications
    import capo_fsx.types.tags


class CreateStorageVirtualMachinePeerRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    storage_virtual_machine_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_id.StorageVirtualMachineId"
    ]
    """<p>Specifies the ID of the SVM on which to create the SVM peer relationship.</p>"""
    peer_svm_name: NotRequired["capo_fsx.types.peer_svm_name.PeerSvmName"]
    """<p>Specifies the name of the SVM to peer with.</p>"""
    peer_cluster_name: NotRequired["capo_fsx.types.peer_cluster_name.PeerClusterName"]
    """<p>Specifies the name of the peer cluster that the peer SVM is on.</p>"""
    applications: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_applications.StorageVirtualMachinePeerApplications"
    ]
    """<p>Specifies the applications that the SVM peer relationship authorizes.</p>"""
    peer_svm_alias: NotRequired["capo_fsx.types.peer_svm_alias.PeerSvmAlias"]
    """<p>Specifies the name that the local cluster uses to identify the peer SVM.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateStorageVirtualMachinePeerRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "storage_virtual_machine_id" in value:
        out["StorageVirtualMachineId"] = value["storage_virtual_machine_id"]
    if "peer_svm_name" in value:
        out["PeerSvmName"] = value["peer_svm_name"]
    if "peer_cluster_name" in value:
        out["PeerClusterName"] = value["peer_cluster_name"]
    if "applications" in value:
        import capo_fsx.types.storage_virtual_machine_peer_applications

        out["Applications"] = (
            capo_fsx.types.storage_virtual_machine_peer_applications.serialize_aws_json_1_1(
                value["applications"]
            )
        )
    if "peer_svm_alias" in value:
        out["PeerSvmAlias"] = value["peer_svm_alias"]
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateStorageVirtualMachinePeerRequest:
    out: CreateStorageVirtualMachinePeerRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("StorageVirtualMachineId") is not None:
        out["storage_virtual_machine_id"] = data["StorageVirtualMachineId"]
    if data.get("PeerSvmName") is not None:
        out["peer_svm_name"] = data["PeerSvmName"]
    if data.get("PeerClusterName") is not None:
        out["peer_cluster_name"] = data["PeerClusterName"]
    if data.get("Applications") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_applications

        out["applications"] = (
            capo_fsx.types.storage_virtual_machine_peer_applications.deserialize_aws_json_1_1(
                data["Applications"]
            )
        )
    if data.get("PeerSvmAlias") is not None:
        out["peer_svm_alias"] = data["PeerSvmAlias"]
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    return out
