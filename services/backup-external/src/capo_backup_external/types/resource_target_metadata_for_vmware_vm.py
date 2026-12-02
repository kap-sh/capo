"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetMetadataForVmwareVm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.mo_id


class ResourceTargetMetadataForVmwareVm(TypedDict, closed=True):
    guest_os_type: NotRequired["str"]
    """The type of guest operating system on the virtual machine."""
    ip_address: NotRequired["str"]
    """The IP address of the virtual machine."""
    logical_size_in_bytes: NotRequired["int"]
    """The logical size of the virtual machine, in bytes."""
    resource_pool_path: NotRequired["str"]
    """The path of the resource pool that contains the virtual machine."""
    virtual_hardware_version: NotRequired["str"]
    """The virtual hardware version of the virtual machine."""
    vm_folder_path: NotRequired["str"]
    """The path of the folder that contains the virtual machine."""
    vm_name: NotRequired["str"]
    """The name of the virtual machine."""
    vm_mo_id: NotRequired["capo_backup_external.types.mo_id.MoId"]
    vmware_tools_status: NotRequired["str"]
    """The status of VMware Tools on the virtual machine."""


# --- restJson1 ser/de ---
def serialize_json(value: ResourceTargetMetadataForVmwareVm) -> dict:
    out: dict = {}
    if "guest_os_type" in value:
        out["GuestOsType"] = value["guest_os_type"]
    if "ip_address" in value:
        out["IpAddress"] = value["ip_address"]
    if "logical_size_in_bytes" in value:
        out["LogicalSizeInBytes"] = value["logical_size_in_bytes"]
    if "resource_pool_path" in value:
        out["ResourcePoolPath"] = value["resource_pool_path"]
    if "virtual_hardware_version" in value:
        out["VirtualHardwareVersion"] = value["virtual_hardware_version"]
    if "vm_folder_path" in value:
        out["VmFolderPath"] = value["vm_folder_path"]
    if "vm_name" in value:
        out["VmName"] = value["vm_name"]
    if "vm_mo_id" in value:
        out["VmMoId"] = value["vm_mo_id"]
    if "vmware_tools_status" in value:
        out["VmwareToolsStatus"] = value["vmware_tools_status"]
    return out


def deserialize_json(data: dict) -> ResourceTargetMetadataForVmwareVm:
    out: ResourceTargetMetadataForVmwareVm = {}  # type: ignore[typeddict-item]
    if data.get("GuestOsType") is not None:
        out["guest_os_type"] = data["GuestOsType"]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("LogicalSizeInBytes") is not None:
        out["logical_size_in_bytes"] = data["LogicalSizeInBytes"]
    if data.get("ResourcePoolPath") is not None:
        out["resource_pool_path"] = data["ResourcePoolPath"]
    if data.get("VirtualHardwareVersion") is not None:
        out["virtual_hardware_version"] = data["VirtualHardwareVersion"]
    if data.get("VmFolderPath") is not None:
        out["vm_folder_path"] = data["VmFolderPath"]
    if data.get("VmName") is not None:
        out["vm_name"] = data["VmName"]
    if data.get("VmMoId") is not None:
        out["vm_mo_id"] = data["VmMoId"]
    if data.get("VmwareToolsStatus") is not None:
        out["vmware_tools_status"] = data["VmwareToolsStatus"]
    return out
