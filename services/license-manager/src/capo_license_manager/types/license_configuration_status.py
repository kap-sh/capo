"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseConfigurationStatus``."""

from typing import Literal, TypeAlias

LicenseConfigurationStatus: TypeAlias = Literal[
    "AVAILABLE",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LicenseConfigurationStatus) -> str:
    return value
