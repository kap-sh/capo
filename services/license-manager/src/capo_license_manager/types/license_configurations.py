"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license_configuration

LicenseConfigurations: TypeAlias = list[
    "capo_license_manager.types.license_configuration.LicenseConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LicenseConfigurations:
    import capo_license_manager.types.license_configuration

    out: LicenseConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.license_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
