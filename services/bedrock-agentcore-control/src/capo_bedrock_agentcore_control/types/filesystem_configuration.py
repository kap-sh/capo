"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#FilesystemConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.capacity_provider_volume_configuration
    import capo_bedrock_agentcore_control.types.efs_access_point_configuration
    import capo_bedrock_agentcore_control.types.s3_bucket_mount_configuration
    import capo_bedrock_agentcore_control.types.s3_files_access_point_configuration
    import capo_bedrock_agentcore_control.types.session_storage_configuration


class FilesystemConfigurationSessionStorageMember(TypedDict, closed=True):
    sessionStorage: "capo_bedrock_agentcore_control.types.session_storage_configuration.SessionStorageConfiguration"


class FilesystemConfigurationS3FilesAccessPointMember(TypedDict, closed=True):
    s3FilesAccessPoint: "capo_bedrock_agentcore_control.types.s3_files_access_point_configuration.S3FilesAccessPointConfiguration"


class FilesystemConfigurationEfsAccessPointMember(TypedDict, closed=True):
    efsAccessPoint: "capo_bedrock_agentcore_control.types.efs_access_point_configuration.EfsAccessPointConfiguration"


class FilesystemConfigurationCapacityProviderVolumeMember(TypedDict, closed=True):
    capacityProviderVolume: "capo_bedrock_agentcore_control.types.capacity_provider_volume_configuration.CapacityProviderVolumeConfiguration"


class FilesystemConfigurationS3BucketMountMember(TypedDict, closed=True):
    s3BucketMount: "capo_bedrock_agentcore_control.types.s3_bucket_mount_configuration.S3BucketMountConfiguration"


FilesystemConfiguration: TypeAlias = (
    FilesystemConfigurationSessionStorageMember
    | FilesystemConfigurationS3FilesAccessPointMember
    | FilesystemConfigurationEfsAccessPointMember
    | FilesystemConfigurationCapacityProviderVolumeMember
    | FilesystemConfigurationS3BucketMountMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: FilesystemConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FilesystemConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "sessionStorage" in value:
        import capo_bedrock_agentcore_control.types.session_storage_configuration

        return {
            "sessionStorage": capo_bedrock_agentcore_control.types.session_storage_configuration._serialize_json(
                value["sessionStorage"]
            )
        }
    elif "s3FilesAccessPoint" in value:
        import capo_bedrock_agentcore_control.types.s3_files_access_point_configuration

        return {
            "s3FilesAccessPoint": capo_bedrock_agentcore_control.types.s3_files_access_point_configuration._serialize_json(
                value["s3FilesAccessPoint"]
            )
        }
    elif "efsAccessPoint" in value:
        import capo_bedrock_agentcore_control.types.efs_access_point_configuration

        return {
            "efsAccessPoint": capo_bedrock_agentcore_control.types.efs_access_point_configuration._serialize_json(
                value["efsAccessPoint"]
            )
        }
    elif "capacityProviderVolume" in value:
        import capo_bedrock_agentcore_control.types.capacity_provider_volume_configuration

        return {
            "capacityProviderVolume": capo_bedrock_agentcore_control.types.capacity_provider_volume_configuration._serialize_json(
                value["capacityProviderVolume"]
            )
        }
    elif "s3BucketMount" in value:
        import capo_bedrock_agentcore_control.types.s3_bucket_mount_configuration

        return {
            "s3BucketMount": capo_bedrock_agentcore_control.types.s3_bucket_mount_configuration._serialize_json(
                value["s3BucketMount"]
            )
        }
    else:
        raise SerializationError("FilesystemConfiguration: no variant present")


def _deserialize_json(data: dict) -> FilesystemConfiguration:
    if data.get("sessionStorage") is not None:
        import capo_bedrock_agentcore_control.types.session_storage_configuration

        return {
            "sessionStorage": capo_bedrock_agentcore_control.types.session_storage_configuration._deserialize_json(
                data["sessionStorage"]
            )
        }
    elif data.get("s3FilesAccessPoint") is not None:
        import capo_bedrock_agentcore_control.types.s3_files_access_point_configuration

        return {
            "s3FilesAccessPoint": capo_bedrock_agentcore_control.types.s3_files_access_point_configuration._deserialize_json(
                data["s3FilesAccessPoint"]
            )
        }
    elif data.get("efsAccessPoint") is not None:
        import capo_bedrock_agentcore_control.types.efs_access_point_configuration

        return {
            "efsAccessPoint": capo_bedrock_agentcore_control.types.efs_access_point_configuration._deserialize_json(
                data["efsAccessPoint"]
            )
        }
    elif data.get("capacityProviderVolume") is not None:
        import capo_bedrock_agentcore_control.types.capacity_provider_volume_configuration

        return {
            "capacityProviderVolume": capo_bedrock_agentcore_control.types.capacity_provider_volume_configuration._deserialize_json(
                data["capacityProviderVolume"]
            )
        }
    elif data.get("s3BucketMount") is not None:
        import capo_bedrock_agentcore_control.types.s3_bucket_mount_configuration

        return {
            "s3BucketMount": capo_bedrock_agentcore_control.types.s3_bucket_mount_configuration._deserialize_json(
                data["s3BucketMount"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FilesystemConfiguration: no recognized variant key")
