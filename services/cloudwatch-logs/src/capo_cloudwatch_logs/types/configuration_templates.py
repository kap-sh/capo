"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ConfigurationTemplates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.configuration_template

ConfigurationTemplates: TypeAlias = list[
    "capo_cloudwatch_logs.types.configuration_template.ConfigurationTemplate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConfigurationTemplates:
    import capo_cloudwatch_logs.types.configuration_template

    out: ConfigurationTemplates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.configuration_template._deserialize_aws_json_1_1(
                item
            )
        )
    return out
