"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseConfigurationAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license_configuration_association

LicenseConfigurationAssociations: TypeAlias = list[
    "capo_license_manager.types.license_configuration_association.LicenseConfigurationAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LicenseConfigurationAssociations:
    import capo_license_manager.types.license_configuration_association

    out: LicenseConfigurationAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.license_configuration_association._deserialize_aws_json_1_1(
                item
            )
        )
    return out
