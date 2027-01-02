"""Generated from Smithy shape ``com.amazonaws.directoryservice#DirectoryConfigurationSettingRequestDetailedStatus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.directory_configuration_status
    import capo_directory_service.types.region_name

DirectoryConfigurationSettingRequestDetailedStatus: TypeAlias = dict[
    "capo_directory_service.types.region_name.RegionName",
    "capo_directory_service.types.directory_configuration_status.DirectoryConfigurationStatus",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DirectoryConfigurationSettingRequestDetailedStatus:
    out: DirectoryConfigurationSettingRequestDetailedStatus = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_directory_service.types.directory_configuration_status

        out[key] = (
            capo_directory_service.types.directory_configuration_status._deserialize_aws_json_1_1(
                value
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DirectoryConfigurationSettingRequestDetailedStatus:
    out: DirectoryConfigurationSettingRequestDetailedStatus = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_directory_service.types.directory_configuration_status

        out[key] = (
            capo_directory_service.types.directory_configuration_status._deserialize_cbor(
                value
            )
        )
    return out
