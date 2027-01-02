"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license

LicenseList: TypeAlias = list["capo_license_manager.types.license.License"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LicenseList:
    import capo_license_manager.types.license

    out: LicenseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_license_manager.types.license._deserialize_aws_json_1_1(item))
    return out
