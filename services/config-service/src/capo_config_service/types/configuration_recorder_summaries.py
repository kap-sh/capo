"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigurationRecorderSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.configuration_recorder_summary

ConfigurationRecorderSummaries: TypeAlias = list[
    "capo_config_service.types.configuration_recorder_summary.ConfigurationRecorderSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConfigurationRecorderSummaries:
    import capo_config_service.types.configuration_recorder_summary

    out: ConfigurationRecorderSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.configuration_recorder_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
