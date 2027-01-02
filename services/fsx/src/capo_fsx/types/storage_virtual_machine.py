"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachine``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.creation_time
    import capo_fsx.types.file_system_id
    import capo_fsx.types.lifecycle_transition_reason
    import capo_fsx.types.resource_arn
    import capo_fsx.types.storage_virtual_machine_id
    import capo_fsx.types.storage_virtual_machine_lifecycle
    import capo_fsx.types.storage_virtual_machine_name
    import capo_fsx.types.storage_virtual_machine_root_volume_security_style
    import capo_fsx.types.storage_virtual_machine_subtype
    import capo_fsx.types.svm_active_directory_configuration
    import capo_fsx.types.svm_endpoints
    import capo_fsx.types.tags
    import capo_fsx.types.uuid


class StorageVirtualMachine(TypedDict, closed=True):
    active_directory_configuration: NotRequired[
        "capo_fsx.types.svm_active_directory_configuration.SvmActiveDirectoryConfiguration"
    ]
    """<p>Describes the Microsoft Active Directory configuration to which the SVM is joined, if applicable.</p>"""
    creation_time: NotRequired["capo_fsx.types.creation_time.CreationTime"]
    endpoints: NotRequired["capo_fsx.types.svm_endpoints.SvmEndpoints"]
    """<p>The endpoints that are used to access data or to manage the SVM using the NetApp ONTAP CLI, REST API, or NetApp CloudManager. They are the <code>Iscsi</code>, <code>Management</code>, <code>Nfs</code>, and <code>Smb</code> endpoints.</p>"""
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    lifecycle: NotRequired[
        "capo_fsx.types.storage_virtual_machine_lifecycle.StorageVirtualMachineLifecycle"
    ]
    """<p>Describes the SVM's lifecycle status.</p> <ul> <li> <p> <code>CREATED</code> - The SVM is fully available for use.</p> </li> <li> <p> <code>CREATING</code> - Amazon FSx is creating the new SVM.</p> </li> <li> <p> <code>DELETING</code> - Amazon FSx is deleting an existing SVM.</p> </li> <li> <p> <code>FAILED</code> - Amazon FSx was unable to create the SVM.</p> </li> <li> <p> <code>MISCONFIGURED</code> - The SVM is in a failed but recoverable state.</p> </li> <li> <p> <code>PENDING</code> - Amazon FSx has not started creating the SVM.</p> </li> </ul>"""
    name: NotRequired[
        "capo_fsx.types.storage_virtual_machine_name.StorageVirtualMachineName"
    ]
    """<p>The name of the SVM, if provisioned.</p>"""
    resource_arn: NotRequired["capo_fsx.types.resource_arn.ResourceARN"]
    storage_virtual_machine_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_id.StorageVirtualMachineId"
    ]
    """<p>The SVM's system generated unique ID.</p>"""
    subtype: NotRequired[
        "capo_fsx.types.storage_virtual_machine_subtype.StorageVirtualMachineSubtype"
    ]
    """<p>Describes the SVM's subtype.</p>"""
    uuid: NotRequired["capo_fsx.types.uuid.UUID"]
    """<p>The SVM's UUID (universally unique identifier).</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]
    lifecycle_transition_reason: NotRequired[
        "capo_fsx.types.lifecycle_transition_reason.LifecycleTransitionReason"
    ]
    """<p>Describes why the SVM lifecycle state changed.</p>"""
    root_volume_security_style: NotRequired[
        "capo_fsx.types.storage_virtual_machine_root_volume_security_style.StorageVirtualMachineRootVolumeSecurityStyle"
    ]
    """<p>The security style of the root volume of the SVM.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StorageVirtualMachine:
    out: StorageVirtualMachine = {}  # type: ignore[typeddict-item]
    if data.get("ActiveDirectoryConfiguration") is not None:
        import capo_fsx.types.svm_active_directory_configuration

        out["active_directory_configuration"] = (
            capo_fsx.types.svm_active_directory_configuration._deserialize_aws_json_1_1(
                data["ActiveDirectoryConfiguration"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_fsx.types.creation_time

        out["creation_time"] = capo_fsx.types.creation_time._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("Endpoints") is not None:
        import capo_fsx.types.svm_endpoints

        out["endpoints"] = capo_fsx.types.svm_endpoints._deserialize_aws_json_1_1(
            data["Endpoints"]
        )
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.storage_virtual_machine_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.storage_virtual_machine_lifecycle._deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("StorageVirtualMachineId") is not None:
        out["storage_virtual_machine_id"] = data["StorageVirtualMachineId"]
    if data.get("Subtype") is not None:
        import capo_fsx.types.storage_virtual_machine_subtype

        out["subtype"] = (
            capo_fsx.types.storage_virtual_machine_subtype._deserialize_aws_json_1_1(
                data["Subtype"]
            )
        )
    if data.get("UUID") is not None:
        out["uuid"] = data["UUID"]
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags._deserialize_aws_json_1_1(data["Tags"])
    if data.get("LifecycleTransitionReason") is not None:
        import capo_fsx.types.lifecycle_transition_reason

        out["lifecycle_transition_reason"] = (
            capo_fsx.types.lifecycle_transition_reason._deserialize_aws_json_1_1(
                data["LifecycleTransitionReason"]
            )
        )
    if data.get("RootVolumeSecurityStyle") is not None:
        import capo_fsx.types.storage_virtual_machine_root_volume_security_style

        out["root_volume_security_style"] = (
            capo_fsx.types.storage_virtual_machine_root_volume_security_style._deserialize_aws_json_1_1(
                data["RootVolumeSecurityStyle"]
            )
        )
    return out
