"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_backup_external.errors import DeserializationError, SerializationError
from capo_backup_external.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_backup_external.types.resource_provider_configuration_for_mssql_server
    import capo_backup_external.types.resource_provider_configuration_for_nas_share
    import capo_backup_external.types.resource_provider_configuration_for_oracledb_cluster
    import capo_backup_external.types.resource_provider_configuration_for_oracledb_server
    import capo_backup_external.types.resource_provider_configuration_for_server_host
    import capo_backup_external.types.resource_provider_configuration_for_vmware_esxi
    import capo_backup_external.types.resource_provider_configuration_for_vmware_vcenter


class ResourceProviderConfigurationMssqlServerMember(TypedDict, closed=True):
    MssqlServer: "capo_backup_external.types.resource_provider_configuration_for_mssql_server.ResourceProviderConfigurationForMssqlServer"


class ResourceProviderConfigurationNasShareMember(TypedDict, closed=True):
    NasShare: "capo_backup_external.types.resource_provider_configuration_for_nas_share.ResourceProviderConfigurationForNasShare"


class ResourceProviderConfigurationOracledbServerMember(TypedDict, closed=True):
    OracledbServer: "capo_backup_external.types.resource_provider_configuration_for_oracledb_server.ResourceProviderConfigurationForOracledbServer"


class ResourceProviderConfigurationOracledbClusterMember(TypedDict, closed=True):
    OracledbCluster: "capo_backup_external.types.resource_provider_configuration_for_oracledb_cluster.ResourceProviderConfigurationForOracledbCluster"


class ResourceProviderConfigurationServerHostMember(TypedDict, closed=True):
    ServerHost: "capo_backup_external.types.resource_provider_configuration_for_server_host.ResourceProviderConfigurationForServerHost"


class ResourceProviderConfigurationVmwareEsxiMember(TypedDict, closed=True):
    VmwareEsxi: "capo_backup_external.types.resource_provider_configuration_for_vmware_esxi.ResourceProviderConfigurationForVmwareEsxi"


class ResourceProviderConfigurationVmwareVcenterMember(TypedDict, closed=True):
    VmwareVcenter: "capo_backup_external.types.resource_provider_configuration_for_vmware_vcenter.ResourceProviderConfigurationForVmwareVcenter"


ResourceProviderConfiguration: TypeAlias = (
    ResourceProviderConfigurationMssqlServerMember
    | ResourceProviderConfigurationNasShareMember
    | ResourceProviderConfigurationOracledbServerMember
    | ResourceProviderConfigurationOracledbClusterMember
    | ResourceProviderConfigurationServerHostMember
    | ResourceProviderConfigurationVmwareEsxiMember
    | ResourceProviderConfigurationVmwareVcenterMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceProviderConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ResourceProviderConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "MssqlServer" in value:
        import capo_backup_external.types.resource_provider_configuration_for_mssql_server

        return {
            "MssqlServer": capo_backup_external.types.resource_provider_configuration_for_mssql_server._serialize_json(
                value["MssqlServer"]
            )
        }
    elif "NasShare" in value:
        import capo_backup_external.types.resource_provider_configuration_for_nas_share

        return {
            "NasShare": capo_backup_external.types.resource_provider_configuration_for_nas_share._serialize_json(
                value["NasShare"]
            )
        }
    elif "OracledbServer" in value:
        import capo_backup_external.types.resource_provider_configuration_for_oracledb_server

        return {
            "OracledbServer": capo_backup_external.types.resource_provider_configuration_for_oracledb_server._serialize_json(
                value["OracledbServer"]
            )
        }
    elif "OracledbCluster" in value:
        import capo_backup_external.types.resource_provider_configuration_for_oracledb_cluster

        return {
            "OracledbCluster": capo_backup_external.types.resource_provider_configuration_for_oracledb_cluster._serialize_json(
                value["OracledbCluster"]
            )
        }
    elif "ServerHost" in value:
        import capo_backup_external.types.resource_provider_configuration_for_server_host

        return {
            "ServerHost": capo_backup_external.types.resource_provider_configuration_for_server_host._serialize_json(
                value["ServerHost"]
            )
        }
    elif "VmwareEsxi" in value:
        import capo_backup_external.types.resource_provider_configuration_for_vmware_esxi

        return {
            "VmwareEsxi": capo_backup_external.types.resource_provider_configuration_for_vmware_esxi._serialize_json(
                value["VmwareEsxi"]
            )
        }
    elif "VmwareVcenter" in value:
        import capo_backup_external.types.resource_provider_configuration_for_vmware_vcenter

        return {
            "VmwareVcenter": capo_backup_external.types.resource_provider_configuration_for_vmware_vcenter._serialize_json(
                value["VmwareVcenter"]
            )
        }
    else:
        raise SerializationError("ResourceProviderConfiguration: no variant present")


def _deserialize_json(data: dict) -> ResourceProviderConfiguration:
    if data.get("MssqlServer") is not None:
        import capo_backup_external.types.resource_provider_configuration_for_mssql_server

        return {
            "MssqlServer": capo_backup_external.types.resource_provider_configuration_for_mssql_server._deserialize_json(
                data["MssqlServer"]
            )
        }
    elif data.get("NasShare") is not None:
        import capo_backup_external.types.resource_provider_configuration_for_nas_share

        return {
            "NasShare": capo_backup_external.types.resource_provider_configuration_for_nas_share._deserialize_json(
                data["NasShare"]
            )
        }
    elif data.get("OracledbServer") is not None:
        import capo_backup_external.types.resource_provider_configuration_for_oracledb_server

        return {
            "OracledbServer": capo_backup_external.types.resource_provider_configuration_for_oracledb_server._deserialize_json(
                data["OracledbServer"]
            )
        }
    elif data.get("OracledbCluster") is not None:
        import capo_backup_external.types.resource_provider_configuration_for_oracledb_cluster

        return {
            "OracledbCluster": capo_backup_external.types.resource_provider_configuration_for_oracledb_cluster._deserialize_json(
                data["OracledbCluster"]
            )
        }
    elif data.get("ServerHost") is not None:
        import capo_backup_external.types.resource_provider_configuration_for_server_host

        return {
            "ServerHost": capo_backup_external.types.resource_provider_configuration_for_server_host._deserialize_json(
                data["ServerHost"]
            )
        }
    elif data.get("VmwareEsxi") is not None:
        import capo_backup_external.types.resource_provider_configuration_for_vmware_esxi

        return {
            "VmwareEsxi": capo_backup_external.types.resource_provider_configuration_for_vmware_esxi._deserialize_json(
                data["VmwareEsxi"]
            )
        }
    elif data.get("VmwareVcenter") is not None:
        import capo_backup_external.types.resource_provider_configuration_for_vmware_vcenter

        return {
            "VmwareVcenter": capo_backup_external.types.resource_provider_configuration_for_vmware_vcenter._deserialize_json(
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
            "ResourceProviderConfiguration: no recognized variant key"
        )
