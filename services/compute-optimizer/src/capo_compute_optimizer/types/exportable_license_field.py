"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ExportableLicenseField``."""

from typing import Literal, TypeAlias

ExportableLicenseField: TypeAlias = Literal[
    "AccountId",
    "ResourceArn",
    "LookbackPeriodInDays",
    "LastRefreshTimestamp",
    "Finding",
    "FindingReasonCodes",
    "CurrentLicenseConfigurationNumberOfCores",
    "CurrentLicenseConfigurationInstanceType",
    "CurrentLicenseConfigurationOperatingSystem",
    "CurrentLicenseConfigurationLicenseName",
    "CurrentLicenseConfigurationLicenseEdition",
    "CurrentLicenseConfigurationLicenseModel",
    "CurrentLicenseConfigurationLicenseVersion",
    "CurrentLicenseConfigurationMetricsSource",
    "RecommendationOptionsOperatingSystem",
    "RecommendationOptionsLicenseEdition",
    "RecommendationOptionsLicenseModel",
    "RecommendationOptionsSavingsOpportunityPercentage",
    "RecommendationOptionsEstimatedMonthlySavingsCurrency",
    "RecommendationOptionsEstimatedMonthlySavingsValue",
    "Tags",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExportableLicenseField) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExportableLicenseField) -> str:
    return value
