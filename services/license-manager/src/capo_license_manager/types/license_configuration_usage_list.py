"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseConfigurationUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license_configuration_usage

LicenseConfigurationUsageList: TypeAlias = list[
    "capo_license_manager.types.license_configuration_usage.LicenseConfigurationUsage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LicenseConfigurationUsageList:
    import capo_license_manager.types.license_configuration_usage

    out: LicenseConfigurationUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.license_configuration_usage._deserialize_aws_json_1_1(
                item
            )
        )
    return out
