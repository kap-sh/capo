"""Generated from Smithy shape ``com.amazonaws.apprunner#AutoScalingConfigurationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apprunner.types.auto_scaling_configuration_summary

AutoScalingConfigurationSummaryList: TypeAlias = list[
    "capo_apprunner.types.auto_scaling_configuration_summary.AutoScalingConfigurationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AutoScalingConfigurationSummaryList:
    import capo_apprunner.types.auto_scaling_configuration_summary

    out: AutoScalingConfigurationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apprunner.types.auto_scaling_configuration_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
