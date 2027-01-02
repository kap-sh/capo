"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetConfigurationForVmwareVm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.vmware_vm_backup_consistency


class ResourceTargetConfigurationForVmwareVm(TypedDict, closed=True):
    backup_consistency: NotRequired[
        "capo_backup_external.types.vmware_vm_backup_consistency.VmwareVmBackupConsistency"
    ]
    """The consistency behavior for the VMware virtual machine backup."""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetConfigurationForVmwareVm) -> dict:
    out: dict = {}
    if "backup_consistency" in value:
        import capo_backup_external.types.vmware_vm_backup_consistency

        out["BackupConsistency"] = (
            capo_backup_external.types.vmware_vm_backup_consistency._serialize_json(
                value["backup_consistency"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ResourceTargetConfigurationForVmwareVm:
    out: ResourceTargetConfigurationForVmwareVm = {}  # type: ignore[typeddict-item]
    if data.get("BackupConsistency") is not None:
        import capo_backup_external.types.vmware_vm_backup_consistency

        out["backup_consistency"] = (
            capo_backup_external.types.vmware_vm_backup_consistency._deserialize_json(
                data["BackupConsistency"]
            )
        )
    return out
