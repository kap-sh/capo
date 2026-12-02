"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_backup_external.errors import DeserializationError, SerializationError
from capo_backup_external.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_backup_external.types.resource_target_metadata_for_mssql_database
    import capo_backup_external.types.resource_target_metadata_for_nas_filesystem
    import capo_backup_external.types.resource_target_metadata_for_oracledb_database
    import capo_backup_external.types.resource_target_metadata_for_server_filesystem
    import capo_backup_external.types.resource_target_metadata_for_vmware_vm


class ResourceTargetMetadataMssqlDatabaseMember(TypedDict, closed=True):
    MssqlDatabase: "capo_backup_external.types.resource_target_metadata_for_mssql_database.ResourceTargetMetadataForMssqlDatabase"


class ResourceTargetMetadataNasFilesystemMember(TypedDict, closed=True):
    NasFilesystem: "capo_backup_external.types.resource_target_metadata_for_nas_filesystem.ResourceTargetMetadataForNasFilesystem"


class ResourceTargetMetadataOracledbDatabaseMember(TypedDict, closed=True):
    OracledbDatabase: "capo_backup_external.types.resource_target_metadata_for_oracledb_database.ResourceTargetMetadataForOracledbDatabase"


class ResourceTargetMetadataServerFilesystemMember(TypedDict, closed=True):
    ServerFilesystem: "capo_backup_external.types.resource_target_metadata_for_server_filesystem.ResourceTargetMetadataForServerFilesystem"


class ResourceTargetMetadataVmwareVmMember(TypedDict, closed=True):
    VmwareVm: "capo_backup_external.types.resource_target_metadata_for_vmware_vm.ResourceTargetMetadataForVmwareVm"


ResourceTargetMetadata: TypeAlias = (
    ResourceTargetMetadataMssqlDatabaseMember
    | ResourceTargetMetadataNasFilesystemMember
    | ResourceTargetMetadataOracledbDatabaseMember
    | ResourceTargetMetadataServerFilesystemMember
    | ResourceTargetMetadataVmwareVmMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ResourceTargetMetadata) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ResourceTargetMetadata: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "MssqlDatabase" in value:
        import capo_backup_external.types.resource_target_metadata_for_mssql_database

        return {
            "MssqlDatabase": capo_backup_external.types.resource_target_metadata_for_mssql_database.serialize_json(
                value["MssqlDatabase"]
            )
        }
    elif "NasFilesystem" in value:
        import capo_backup_external.types.resource_target_metadata_for_nas_filesystem

        return {
            "NasFilesystem": capo_backup_external.types.resource_target_metadata_for_nas_filesystem.serialize_json(
                value["NasFilesystem"]
            )
        }
    elif "OracledbDatabase" in value:
        import capo_backup_external.types.resource_target_metadata_for_oracledb_database

        return {
            "OracledbDatabase": capo_backup_external.types.resource_target_metadata_for_oracledb_database.serialize_json(
                value["OracledbDatabase"]
            )
        }
    elif "ServerFilesystem" in value:
        import capo_backup_external.types.resource_target_metadata_for_server_filesystem

        return {
            "ServerFilesystem": capo_backup_external.types.resource_target_metadata_for_server_filesystem.serialize_json(
                value["ServerFilesystem"]
            )
        }
    elif "VmwareVm" in value:
        import capo_backup_external.types.resource_target_metadata_for_vmware_vm

        return {
            "VmwareVm": capo_backup_external.types.resource_target_metadata_for_vmware_vm.serialize_json(
                value["VmwareVm"]
            )
        }
    else:
        raise SerializationError("ResourceTargetMetadata: no variant present")


def deserialize_json(data: dict) -> ResourceTargetMetadata:
    if data.get("MssqlDatabase") is not None:
        import capo_backup_external.types.resource_target_metadata_for_mssql_database

        return {
            "MssqlDatabase": capo_backup_external.types.resource_target_metadata_for_mssql_database.deserialize_json(
                data["MssqlDatabase"]
            )
        }
    elif data.get("NasFilesystem") is not None:
        import capo_backup_external.types.resource_target_metadata_for_nas_filesystem

        return {
            "NasFilesystem": capo_backup_external.types.resource_target_metadata_for_nas_filesystem.deserialize_json(
                data["NasFilesystem"]
            )
        }
    elif data.get("OracledbDatabase") is not None:
        import capo_backup_external.types.resource_target_metadata_for_oracledb_database

        return {
            "OracledbDatabase": capo_backup_external.types.resource_target_metadata_for_oracledb_database.deserialize_json(
                data["OracledbDatabase"]
            )
        }
    elif data.get("ServerFilesystem") is not None:
        import capo_backup_external.types.resource_target_metadata_for_server_filesystem

        return {
            "ServerFilesystem": capo_backup_external.types.resource_target_metadata_for_server_filesystem.deserialize_json(
                data["ServerFilesystem"]
            )
        }
    elif data.get("VmwareVm") is not None:
        import capo_backup_external.types.resource_target_metadata_for_vmware_vm

        return {
            "VmwareVm": capo_backup_external.types.resource_target_metadata_for_vmware_vm.deserialize_json(
                data["VmwareVm"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ResourceTargetMetadata: no recognized variant key")
