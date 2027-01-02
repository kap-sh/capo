"""Generated from Smithy shape ``com.amazonaws.licensemanager#GrantedLicenseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.granted_license

GrantedLicenseList: TypeAlias = list[
    "capo_license_manager.types.granted_license.GrantedLicense"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GrantedLicenseList:
    import capo_license_manager.types.granted_license

    out: GrantedLicenseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.granted_license._deserialize_aws_json_1_1(item)
        )
    return out
