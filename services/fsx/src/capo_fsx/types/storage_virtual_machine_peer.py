"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_system_id
    import capo_fsx.types.lifecycle_transition_reason
    import capo_fsx.types.peer_cluster_name
    import capo_fsx.types.peer_svm_alias
    import capo_fsx.types.peer_svm_name
    import capo_fsx.types.resource_arn
    import capo_fsx.types.storage_virtual_machine_id
    import capo_fsx.types.storage_virtual_machine_peer_applications
    import capo_fsx.types.storage_virtual_machine_peer_id
    import capo_fsx.types.storage_virtual_machine_peer_lifecycle
    import capo_fsx.types.storage_virtual_machine_peer_state
    import capo_fsx.types.tags
    import capo_fsx.types.uuid


class StorageVirtualMachinePeer(TypedDict, closed=True):
    resource_arn: NotRequired["capo_fsx.types.resource_arn.ResourceARN"]
    storage_virtual_machine_peer_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_id.StorageVirtualMachinePeerId"
    ]
    """<p>The system-generated, unique ID of the SVM peer.</p>"""
    storage_virtual_machine_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_id.StorageVirtualMachineId"
    ]
    """<p>The ID of the SVM on the file system that the SVM peer relationship belongs to.</p>"""
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>The globally unique ID of the file system, assigned by Amazon FSx.</p>"""
    lifecycle: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_lifecycle.StorageVirtualMachinePeerLifecycle"
    ]
    """<p>The lifecycle status of the SVM peer can be one of the following:</p> <ul> <li> <p> <code>CREATED</code> – The SVM peer is fully available for use.</p> </li> <li> <p> <code>CREATING</code> – Amazon FSx is creating the SVM peer.</p> </li> <li> <p> <code>DELETING</code> – Amazon FSx is deleting the SVM peer.</p> </li> <li> <p> <code>FAILED</code> – Amazon FSx was unable to create the SVM peer.</p> </li> </ul>"""
    lifecycle_transition_reason: NotRequired[
        "capo_fsx.types.lifecycle_transition_reason.LifecycleTransitionReason"
    ]
    """<p>The reason why the SVM peer lifecycle status changed.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]
    peer_svm_name: NotRequired["capo_fsx.types.peer_svm_name.PeerSvmName"]
    """<p>The name of the SVM on the peer cluster.</p>"""
    peer_svm_alias: NotRequired["capo_fsx.types.peer_svm_alias.PeerSvmAlias"]
    """<p>The name that the local cluster uses to identify the peer SVM.</p>"""
    peer_cluster_name: NotRequired["capo_fsx.types.peer_cluster_name.PeerClusterName"]
    """<p>The name of the peer cluster that the peer SVM is on.</p>"""
    applications: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_applications.StorageVirtualMachinePeerApplications"
    ]
    """<p>The applications that the SVM peer relationship authorizes. The applications can be one or more of the following:</p> <ul> <li> <p> <code>SNAPMIRROR</code> – SnapMirror replication.</p> </li> <li> <p> <code>FILE_COPY</code> – File copy.</p> </li> <li> <p> <code>LUN_COPY</code> – LUN copy.</p> </li> <li> <p> <code>FLEXCACHE</code> – FlexCache.</p> </li> </ul>"""
    state: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_state.StorageVirtualMachinePeerState"
    ]
    """<p>The state of the SVM peer relationship in ONTAP can be one of the following:</p> <ul> <li> <p> <code>PEERED</code> – The SVM peer relationship is established.</p> </li> <li> <p> <code>INITIATED</code> – The local cluster sent a peering request to the peer SVM.</p> </li> <li> <p> <code>PENDING</code> – A peering request from the peer SVM is waiting for acceptance.</p> </li> <li> <p> <code>INITIALIZING</code> – ONTAP is setting up the SVM peer relationship.</p> </li> <li> <p> <code>SUSPENDED</code> – The SVM peer relationship is suspended.</p> </li> <li> <p> <code>REJECTED</code> – The peering request was rejected.</p> </li> </ul>"""
    uuid: NotRequired["capo_fsx.types.uuid.UUID"]
    """<p>The SVM peer's universally unique identifier (UUID).</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StorageVirtualMachinePeer) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "storage_virtual_machine_peer_id" in value:
        out["StorageVirtualMachinePeerId"] = value["storage_virtual_machine_peer_id"]
    if "storage_virtual_machine_id" in value:
        out["StorageVirtualMachineId"] = value["storage_virtual_machine_id"]
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "lifecycle" in value:
        import capo_fsx.types.storage_virtual_machine_peer_lifecycle

        out["Lifecycle"] = (
            capo_fsx.types.storage_virtual_machine_peer_lifecycle.serialize_aws_json_1_1(
                value["lifecycle"]
            )
        )
    if "lifecycle_transition_reason" in value:
        import capo_fsx.types.lifecycle_transition_reason

        out["LifecycleTransitionReason"] = (
            capo_fsx.types.lifecycle_transition_reason.serialize_aws_json_1_1(
                value["lifecycle_transition_reason"]
            )
        )
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    if "peer_svm_name" in value:
        out["PeerSvmName"] = value["peer_svm_name"]
    if "peer_svm_alias" in value:
        out["PeerSvmAlias"] = value["peer_svm_alias"]
    if "peer_cluster_name" in value:
        out["PeerClusterName"] = value["peer_cluster_name"]
    if "applications" in value:
        import capo_fsx.types.storage_virtual_machine_peer_applications

        out["Applications"] = (
            capo_fsx.types.storage_virtual_machine_peer_applications.serialize_aws_json_1_1(
                value["applications"]
            )
        )
    if "state" in value:
        import capo_fsx.types.storage_virtual_machine_peer_state

        out["State"] = (
            capo_fsx.types.storage_virtual_machine_peer_state.serialize_aws_json_1_1(
                value["state"]
            )
        )
    if "uuid" in value:
        out["UUID"] = value["uuid"]
    return out


def deserialize_aws_json_1_1(data: dict) -> StorageVirtualMachinePeer:
    out: StorageVirtualMachinePeer = {}  # type: ignore[typeddict-item]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("StorageVirtualMachinePeerId") is not None:
        out["storage_virtual_machine_peer_id"] = data["StorageVirtualMachinePeerId"]
    if data.get("StorageVirtualMachineId") is not None:
        out["storage_virtual_machine_id"] = data["StorageVirtualMachineId"]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.storage_virtual_machine_peer_lifecycle.deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    if data.get("LifecycleTransitionReason") is not None:
        import capo_fsx.types.lifecycle_transition_reason

        out["lifecycle_transition_reason"] = (
            capo_fsx.types.lifecycle_transition_reason.deserialize_aws_json_1_1(
                data["LifecycleTransitionReason"]
            )
        )
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    if data.get("PeerSvmName") is not None:
        out["peer_svm_name"] = data["PeerSvmName"]
    if data.get("PeerSvmAlias") is not None:
        out["peer_svm_alias"] = data["PeerSvmAlias"]
    if data.get("PeerClusterName") is not None:
        out["peer_cluster_name"] = data["PeerClusterName"]
    if data.get("Applications") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_applications

        out["applications"] = (
            capo_fsx.types.storage_virtual_machine_peer_applications.deserialize_aws_json_1_1(
                data["Applications"]
            )
        )
    if data.get("State") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_state

        out["state"] = (
            capo_fsx.types.storage_virtual_machine_peer_state.deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("UUID") is not None:
        out["uuid"] = data["UUID"]
    return out
