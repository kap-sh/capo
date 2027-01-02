"""Generated from Smithy shape ``com.amazonaws.licensemanager#ReportType``."""

from typing import Literal, TypeAlias, cast

ReportType: TypeAlias = Literal[
    "LicenseConfigurationSummaryReport",
    "LicenseConfigurationUsageReport",
    "LicenseAssetGroupUsageReport",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReportType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ReportType:
    return cast(ReportType, data)
