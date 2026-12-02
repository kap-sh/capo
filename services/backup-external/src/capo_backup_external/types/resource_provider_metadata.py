"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_backup_external.errors import DeserializationError, SerializationError
from capo_backup_external.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_backup_external.types.resource_provider_metadata_for_mssql_server
    import capo_backup_external.types.resource_provider_metadata_for_nas_share
    import capo_backup_external.types.resource_provider_metadata_for_oracledb_cluster
    import capo_backup_external.types.resource_provider_metadata_for_oracledb_server
    import capo_backup_external.types.resource_provider_metadata_for_server_host
    import capo_backup_external.types.resource_provider_metadata_for_vmware_esxi
    import capo_backup_external.types.resource_provider_metadata_for_vmware_vcenter


class ResourceProviderMetadataMssqlServerMember(TypedDict, closed=True):
    MssqlServer: "capo_backup_external.types.resource_provider_metadata_for_mssql_server.ResourceProviderMetadataForMssqlServer"


class ResourceProviderMetadataNasShareMember(TypedDict, closed=True):
    NasShare: "capo_backup_external.types.resource_provider_metadata_for_nas_share.ResourceProviderMetadataForNasShare"


class ResourceProviderMetadataOracledbServerMember(TypedDict, closed=True):
    OracledbServer: "capo_backup_external.types.resource_provider_metadata_for_oracledb_server.ResourceProviderMetadataForOracledbServer"


class ResourceProviderMetadataOracledbClusterMember(TypedDict, closed=True):
    OracledbCluster: "capo_backup_external.types.resource_provider_metadata_for_oracledb_cluster.ResourceProviderMetadataForOracledbCluster"


class ResourceProviderMetadataServerHostMember(TypedDict, closed=True):
    ServerHost: "capo_backup_external.types.resource_provider_metadata_for_server_host.ResourceProviderMetadataForServerHost"


class ResourceProviderMetadataVmwareEsxiMember(TypedDict, closed=True):
    VmwareEsxi: "capo_backup_external.types.resource_provider_metadata_for_vmware_esxi.ResourceProviderMetadataForVmwareEsxi"


class ResourceProviderMetadataVmwareVcenterMember(TypedDict, closed=True):
    VmwareVcenter: "capo_backup_external.types.resource_provider_metadata_for_vmware_vcenter.ResourceProviderMetadataForVmwareVcenter"


ResourceProviderMetadata: TypeAlias = (
    ResourceProviderMetadataMssqlServerMember
    | ResourceProviderMetadataNasShareMember
    | ResourceProviderMetadataOracledbServerMember
    | ResourceProviderMetadataOracledbClusterMember
    | ResourceProviderMetadataServerHostMember
    | ResourceProviderMetadataVmwareEsxiMember
    | ResourceProviderMetadataVmwareVcenterMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ResourceProviderMetadata) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ResourceProviderMetadata: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "MssqlServer" in value:
        import capo_backup_external.types.resource_provider_metadata_for_mssql_server

        return {
            "MssqlServer": capo_backup_external.types.resource_provider_metadata_for_mssql_server.serialize_json(
                value["MssqlServer"]
            )
        }
    elif "NasShare" in value:
        import capo_backup_external.types.resource_provider_metadata_for_nas_share

        return {
            "NasShare": capo_backup_external.types.resource_provider_metadata_for_nas_share.serialize_json(
                value["NasShare"]
            )
        }
    elif "OracledbServer" in value:
        import capo_backup_external.types.resource_provider_metadata_for_oracledb_server

        return {
            "OracledbServer": capo_backup_external.types.resource_provider_metadata_for_oracledb_server.serialize_json(
                value["OracledbServer"]
            )
        }
    elif "OracledbCluster" in value:
        import capo_backup_external.types.resource_provider_metadata_for_oracledb_cluster

        return {
            "OracledbCluster": capo_backup_external.types.resource_provider_metadata_for_oracledb_cluster.serialize_json(
                value["OracledbCluster"]
            )
        }
    elif "ServerHost" in value:
        import capo_backup_external.types.resource_provider_metadata_for_server_host

        return {
            "ServerHost": capo_backup_external.types.resource_provider_metadata_for_server_host.serialize_json(
                value["ServerHost"]
            )
        }
    elif "VmwareEsxi" in value:
        import capo_backup_external.types.resource_provider_metadata_for_vmware_esxi

        return {
            "VmwareEsxi": capo_backup_external.types.resource_provider_metadata_for_vmware_esxi.serialize_json(
                value["VmwareEsxi"]
            )
        }
    elif "VmwareVcenter" in value:
        import capo_backup_external.types.resource_provider_metadata_for_vmware_vcenter

        return {
            "VmwareVcenter": capo_backup_external.types.resource_provider_metadata_for_vmware_vcenter.serialize_json(
                value["VmwareVcenter"]
            )
        }
    else:
        raise SerializationError("ResourceProviderMetadata: no variant present")


def deserialize_json(data: dict) -> ResourceProviderMetadata:
    if data.get("MssqlServer") is not None:
        import capo_backup_external.types.resource_provider_metadata_for_mssql_server

        return {
            "MssqlServer": capo_backup_external.types.resource_provider_metadata_for_mssql_server.deserialize_json(
                data["MssqlServer"]
            )
        }
    elif data.get("NasShare") is not None:
        import capo_backup_external.types.resource_provider_metadata_for_nas_share

        return {
            "NasShare": capo_backup_external.types.resource_provider_metadata_for_nas_share.deserialize_json(
                data["NasShare"]
            )
        }
    elif data.get("OracledbServer") is not None:
        import capo_backup_external.types.resource_provider_metadata_for_oracledb_server

        return {
            "OracledbServer": capo_backup_external.types.resource_provider_metadata_for_oracledb_server.deserialize_json(
                data["OracledbServer"]
            )
        }
    elif data.get("OracledbCluster") is not None:
        import capo_backup_external.types.resource_provider_metadata_for_oracledb_cluster

        return {
            "OracledbCluster": capo_backup_external.types.resource_provider_metadata_for_oracledb_cluster.deserialize_json(
                data["OracledbCluster"]
            )
        }
    elif data.get("ServerHost") is not None:
        import capo_backup_external.types.resource_provider_metadata_for_server_host

        return {
            "ServerHost": capo_backup_external.types.resource_provider_metadata_for_server_host.deserialize_json(
                data["ServerHost"]
            )
        }
    elif data.get("VmwareEsxi") is not None:
        import capo_backup_external.types.resource_provider_metadata_for_vmware_esxi

        return {
            "VmwareEsxi": capo_backup_external.types.resource_provider_metadata_for_vmware_esxi.deserialize_json(
                data["VmwareEsxi"]
            )
        }
    elif data.get("VmwareVcenter") is not None:
        import capo_backup_external.types.resource_provider_metadata_for_vmware_vcenter

        return {
            "VmwareVcenter": capo_backup_external.types.resource_provider_metadata_for_vmware_vcenter.deserialize_json(
                data["VmwareVcenter"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ResourceProviderMetadata: no recognized variant key"
        )
