"""Generated from Smithy shape ``com.amazonaws.apprunner#ObservabilityConfigurationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apprunner.types.observability_configuration_summary

ObservabilityConfigurationSummaryList: TypeAlias = list[
    "capo_apprunner.types.observability_configuration_summary.ObservabilityConfigurationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ObservabilityConfigurationSummaryList:
    import capo_apprunner.types.observability_configuration_summary

    out: ObservabilityConfigurationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apprunner.types.observability_configuration_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
