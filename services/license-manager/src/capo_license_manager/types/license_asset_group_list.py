"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseAssetGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license_asset_group

LicenseAssetGroupList: TypeAlias = list[
    "capo_license_manager.types.license_asset_group.LicenseAssetGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LicenseAssetGroupList:
    import capo_license_manager.types.license_asset_group

    out: LicenseAssetGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.license_asset_group._deserialize_aws_json_1_1(
                item
            )
        )
    return out
