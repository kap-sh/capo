"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license_specification

LicenseSpecifications: TypeAlias = list[
    "capo_license_manager.types.license_specification.LicenseSpecification"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LicenseSpecifications) -> list:
    import capo_license_manager.types.license_specification

    out: list = []
    for item in value:
        out.append(
            capo_license_manager.types.license_specification._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> LicenseSpecifications:
    import capo_license_manager.types.license_specification

    out: LicenseSpecifications = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.license_specification._deserialize_aws_json_1_1(
                item
            )
        )
    return out
