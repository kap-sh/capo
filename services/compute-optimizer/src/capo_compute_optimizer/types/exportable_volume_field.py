"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ExportableVolumeField``."""

from typing import Literal, TypeAlias

ExportableVolumeField: TypeAlias = Literal[
    "AccountId",
    "VolumeArn",
    "Finding",
    "UtilizationMetricsVolumeReadOpsPerSecondMaximum",
    "UtilizationMetricsVolumeWriteOpsPerSecondMaximum",
    "UtilizationMetricsVolumeReadBytesPerSecondMaximum",
    "UtilizationMetricsVolumeWriteBytesPerSecondMaximum",
    "UtilizationMetricsVolumeIOPSExceededMaximum",
    "UtilizationMetricsVolumeThroughputExceededMaximum",
    "LookbackPeriodInDays",
    "CurrentConfigurationVolumeType",
    "CurrentConfigurationVolumeBaselineIOPS",
    "CurrentConfigurationVolumeBaselineThroughput",
    "CurrentConfigurationVolumeBurstIOPS",
    "CurrentConfigurationVolumeBurstThroughput",
    "CurrentConfigurationVolumeSize",
    "CurrentMonthlyPrice",
    "RecommendationOptionsConfigurationVolumeType",
    "RecommendationOptionsConfigurationVolumeBaselineIOPS",
    "RecommendationOptionsConfigurationVolumeBaselineThroughput",
    "RecommendationOptionsConfigurationVolumeBurstIOPS",
    "RecommendationOptionsConfigurationVolumeBurstThroughput",
    "RecommendationOptionsConfigurationVolumeSize",
    "RecommendationOptionsMonthlyPrice",
    "RecommendationOptionsPerformanceRisk",
    "LastRefreshTimestamp",
    "CurrentPerformanceRisk",
    "RecommendationOptionsSavingsOpportunityPercentage",
    "RecommendationOptionsEstimatedMonthlySavingsCurrency",
    "RecommendationOptionsEstimatedMonthlySavingsValue",
    "Tags",
    "RootVolume",
    "CurrentConfigurationRootVolume",
    "EffectiveRecommendationPreferencesSavingsEstimationMode",
    "RecommendationOptionsSavingsOpportunityAfterDiscountsPercentage",
    "RecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts",
    "RecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts",
    "EffectiveRecommendationPreferencesLookBackPeriod",
    "UtilizationMetricsVolumeConsumedBytesMaximum",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExportableVolumeField) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExportableVolumeField) -> str:
    return value
