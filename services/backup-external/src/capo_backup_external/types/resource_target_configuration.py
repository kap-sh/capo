"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_backup_external.errors import DeserializationError, SerializationError
from capo_backup_external.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_backup_external.types.resource_target_configuration_for_mssql_database
    import capo_backup_external.types.resource_target_configuration_for_nas_filesystem
    import capo_backup_external.types.resource_target_configuration_for_oracledb_database
    import capo_backup_external.types.resource_target_configuration_for_server_filesystem
    import capo_backup_external.types.resource_target_configuration_for_vmware_vm


class ResourceTargetConfigurationMssqlDatabaseMember(TypedDict, closed=True):
    MssqlDatabase: "capo_backup_external.types.resource_target_configuration_for_mssql_database.ResourceTargetConfigurationForMssqlDatabase"


class ResourceTargetConfigurationNasFilesystemMember(TypedDict, closed=True):
    NasFilesystem: "capo_backup_external.types.resource_target_configuration_for_nas_filesystem.ResourceTargetConfigurationForNasFilesystem"


class ResourceTargetConfigurationOracledbDatabaseMember(TypedDict, closed=True):
    OracledbDatabase: "capo_backup_external.types.resource_target_configuration_for_oracledb_database.ResourceTargetConfigurationForOracledbDatabase"


class ResourceTargetConfigurationServerFilesystemMember(TypedDict, closed=True):
    ServerFilesystem: "capo_backup_external.types.resource_target_configuration_for_server_filesystem.ResourceTargetConfigurationForServerFilesystem"


class ResourceTargetConfigurationVmwareVmMember(TypedDict, closed=True):
    VmwareVm: "capo_backup_external.types.resource_target_configuration_for_vmware_vm.ResourceTargetConfigurationForVmwareVm"


ResourceTargetConfiguration: TypeAlias = (
    ResourceTargetConfigurationMssqlDatabaseMember
    | ResourceTargetConfigurationNasFilesystemMember
    | ResourceTargetConfigurationOracledbDatabaseMember
    | ResourceTargetConfigurationServerFilesystemMember
    | ResourceTargetConfigurationVmwareVmMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ResourceTargetConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "MssqlDatabase" in value:
        import capo_backup_external.types.resource_target_configuration_for_mssql_database

        return {
            "MssqlDatabase": capo_backup_external.types.resource_target_configuration_for_mssql_database._serialize_json(
                value["MssqlDatabase"]
            )
        }
    elif "NasFilesystem" in value:
        import capo_backup_external.types.resource_target_configuration_for_nas_filesystem

        return {
            "NasFilesystem": capo_backup_external.types.resource_target_configuration_for_nas_filesystem._serialize_json(
                value["NasFilesystem"]
            )
        }
    elif "OracledbDatabase" in value:
        import capo_backup_external.types.resource_target_configuration_for_oracledb_database

        return {
            "OracledbDatabase": capo_backup_external.types.resource_target_configuration_for_oracledb_database._serialize_json(
                value["OracledbDatabase"]
            )
        }
    elif "ServerFilesystem" in value:
        import capo_backup_external.types.resource_target_configuration_for_server_filesystem

        return {
            "ServerFilesystem": capo_backup_external.types.resource_target_configuration_for_server_filesystem._serialize_json(
                value["ServerFilesystem"]
            )
        }
    elif "VmwareVm" in value:
        import capo_backup_external.types.resource_target_configuration_for_vmware_vm

        return {
            "VmwareVm": capo_backup_external.types.resource_target_configuration_for_vmware_vm._serialize_json(
                value["VmwareVm"]
            )
        }
    else:
        raise SerializationError("ResourceTargetConfiguration: no variant present")


def _deserialize_json(data: dict) -> ResourceTargetConfiguration:
    if data.get("MssqlDatabase") is not None:
        import capo_backup_external.types.resource_target_configuration_for_mssql_database

        return {
            "MssqlDatabase": capo_backup_external.types.resource_target_configuration_for_mssql_database._deserialize_json(
                data["MssqlDatabase"]
            )
        }
    elif data.get("NasFilesystem") is not None:
        import capo_backup_external.types.resource_target_configuration_for_nas_filesystem

        return {
            "NasFilesystem": capo_backup_external.types.resource_target_configuration_for_nas_filesystem._deserialize_json(
                data["NasFilesystem"]
            )
        }
    elif data.get("OracledbDatabase") is not None:
        import capo_backup_external.types.resource_target_configuration_for_oracledb_database

        return {
            "OracledbDatabase": capo_backup_external.types.resource_target_configuration_for_oracledb_database._deserialize_json(
                data["OracledbDatabase"]
            )
        }
    elif data.get("ServerFilesystem") is not None:
        import capo_backup_external.types.resource_target_configuration_for_server_filesystem

        return {
            "ServerFilesystem": capo_backup_external.types.resource_target_configuration_for_server_filesystem._deserialize_json(
                data["ServerFilesystem"]
            )
        }
    elif data.get("VmwareVm") is not None:
        import capo_backup_external.types.resource_target_configuration_for_vmware_vm

        return {
            "VmwareVm": capo_backup_external.types.resource_target_configuration_for_vmware_vm._deserialize_json(
                data["VmwareVm"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ResourceTargetConfiguration: no recognized variant key"
        )


def _redact_sensitive(value: ResourceTargetConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ServerFilesystem" in value:
        import capo_backup_external.types.resource_target_configuration_for_server_filesystem

        out["ServerFilesystem"] = (
            capo_backup_external.types.resource_target_configuration_for_server_filesystem._redact_sensitive(
                value["ServerFilesystem"]
            )
        )
    return out
