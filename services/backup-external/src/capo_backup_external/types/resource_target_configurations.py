"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetConfigurations``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.resource_target_configuration_for_mssql_database
    import capo_backup_external.types.resource_target_configuration_for_nas_filesystem
    import capo_backup_external.types.resource_target_configuration_for_oracledb_database
    import capo_backup_external.types.resource_target_configuration_for_server_filesystem
    import capo_backup_external.types.resource_target_configuration_for_vmware_vm


class ResourceTargetConfigurations(TypedDict, closed=True):
    mssql_database: NotRequired[
        "capo_backup_external.types.resource_target_configuration_for_mssql_database.ResourceTargetConfigurationForMssqlDatabase"
    ]
    """The default backup configuration for a Microsoft SQL Server database."""
    nas_filesystem: NotRequired[
        "capo_backup_external.types.resource_target_configuration_for_nas_filesystem.ResourceTargetConfigurationForNasFilesystem"
    ]
    """The default backup configuration for a network-attached storage (NAS) filesystem."""
    oracledb_database: NotRequired[
        "capo_backup_external.types.resource_target_configuration_for_oracledb_database.ResourceTargetConfigurationForOracledbDatabase"
    ]
    """The default backup configuration for an Oracle database."""
    server_filesystem: NotRequired[
        "capo_backup_external.types.resource_target_configuration_for_server_filesystem.ResourceTargetConfigurationForServerFilesystem"
    ]
    """The default backup configuration for a server filesystem."""
    vmware_vm: NotRequired[
        "capo_backup_external.types.resource_target_configuration_for_vmware_vm.ResourceTargetConfigurationForVmwareVm"
    ]
    """The default backup configuration for a VMware virtual machine."""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetConfigurations) -> dict:
    out: dict = {}
    if "mssql_database" in value:
        import capo_backup_external.types.resource_target_configuration_for_mssql_database

        out["MssqlDatabase"] = (
            capo_backup_external.types.resource_target_configuration_for_mssql_database._serialize_json(
                value["mssql_database"]
            )
        )
    if "nas_filesystem" in value:
        import capo_backup_external.types.resource_target_configuration_for_nas_filesystem

        out["NasFilesystem"] = (
            capo_backup_external.types.resource_target_configuration_for_nas_filesystem._serialize_json(
                value["nas_filesystem"]
            )
        )
    if "oracledb_database" in value:
        import capo_backup_external.types.resource_target_configuration_for_oracledb_database

        out["OracledbDatabase"] = (
            capo_backup_external.types.resource_target_configuration_for_oracledb_database._serialize_json(
                value["oracledb_database"]
            )
        )
    if "server_filesystem" in value:
        import capo_backup_external.types.resource_target_configuration_for_server_filesystem

        out["ServerFilesystem"] = (
            capo_backup_external.types.resource_target_configuration_for_server_filesystem._serialize_json(
                value["server_filesystem"]
            )
        )
    if "vmware_vm" in value:
        import capo_backup_external.types.resource_target_configuration_for_vmware_vm

        out["VmwareVm"] = (
            capo_backup_external.types.resource_target_configuration_for_vmware_vm._serialize_json(
                value["vmware_vm"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ResourceTargetConfigurations:
    out: ResourceTargetConfigurations = {}  # type: ignore[typeddict-item]
    if data.get("MssqlDatabase") is not None:
        import capo_backup_external.types.resource_target_configuration_for_mssql_database

        out["mssql_database"] = (
            capo_backup_external.types.resource_target_configuration_for_mssql_database._deserialize_json(
                data["MssqlDatabase"]
            )
        )
    if data.get("NasFilesystem") is not None:
        import capo_backup_external.types.resource_target_configuration_for_nas_filesystem

        out["nas_filesystem"] = (
            capo_backup_external.types.resource_target_configuration_for_nas_filesystem._deserialize_json(
                data["NasFilesystem"]
            )
        )
    if data.get("OracledbDatabase") is not None:
        import capo_backup_external.types.resource_target_configuration_for_oracledb_database

        out["oracledb_database"] = (
            capo_backup_external.types.resource_target_configuration_for_oracledb_database._deserialize_json(
                data["OracledbDatabase"]
            )
        )
    if data.get("ServerFilesystem") is not None:
        import capo_backup_external.types.resource_target_configuration_for_server_filesystem

        out["server_filesystem"] = (
            capo_backup_external.types.resource_target_configuration_for_server_filesystem._deserialize_json(
                data["ServerFilesystem"]
            )
        )
    if data.get("VmwareVm") is not None:
        import capo_backup_external.types.resource_target_configuration_for_vmware_vm

        out["vmware_vm"] = (
            capo_backup_external.types.resource_target_configuration_for_vmware_vm._deserialize_json(
                data["VmwareVm"]
            )
        )
    return out


def _redact_sensitive(value: ResourceTargetConfigurations) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "server_filesystem" in value:
        import capo_backup_external.types.resource_target_configuration_for_server_filesystem

        out["server_filesystem"] = (
            capo_backup_external.types.resource_target_configuration_for_server_filesystem._redact_sensitive(
                value["server_filesystem"]
            )
        )
    return out
