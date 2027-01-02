"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ExportableLambdaFunctionField``."""

from typing import Literal, TypeAlias

ExportableLambdaFunctionField: TypeAlias = Literal[
    "AccountId",
    "FunctionArn",
    "FunctionVersion",
    "Finding",
    "FindingReasonCodes",
    "NumberOfInvocations",
    "UtilizationMetricsDurationMaximum",
    "UtilizationMetricsDurationAverage",
    "UtilizationMetricsMemoryMaximum",
    "UtilizationMetricsMemoryAverage",
    "LookbackPeriodInDays",
    "CurrentConfigurationMemorySize",
    "CurrentConfigurationTimeout",
    "CurrentCostTotal",
    "CurrentCostAverage",
    "RecommendationOptionsConfigurationMemorySize",
    "RecommendationOptionsCostLow",
    "RecommendationOptionsCostHigh",
    "RecommendationOptionsProjectedUtilizationMetricsDurationLowerBound",
    "RecommendationOptionsProjectedUtilizationMetricsDurationUpperBound",
    "RecommendationOptionsProjectedUtilizationMetricsDurationExpected",
    "LastRefreshTimestamp",
    "CurrentPerformanceRisk",
    "RecommendationOptionsSavingsOpportunityPercentage",
    "RecommendationOptionsEstimatedMonthlySavingsCurrency",
    "RecommendationOptionsEstimatedMonthlySavingsValue",
    "Tags",
    "EffectiveRecommendationPreferencesSavingsEstimationMode",
    "RecommendationOptionsSavingsOpportunityAfterDiscountsPercentage",
    "RecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts",
    "RecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExportableLambdaFunctionField) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExportableLambdaFunctionField) -> str:
    return value
