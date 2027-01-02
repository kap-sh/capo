"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseAssetGroupConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license_asset_group_configuration

LicenseAssetGroupConfigurationList: TypeAlias = list[
    "capo_license_manager.types.license_asset_group_configuration.LicenseAssetGroupConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LicenseAssetGroupConfigurationList) -> list:
    import capo_license_manager.types.license_asset_group_configuration

    out: list = []
    for item in value:
        out.append(
            capo_license_manager.types.license_asset_group_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> LicenseAssetGroupConfigurationList:
    import capo_license_manager.types.license_asset_group_configuration

    out: LicenseAssetGroupConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.license_asset_group_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
