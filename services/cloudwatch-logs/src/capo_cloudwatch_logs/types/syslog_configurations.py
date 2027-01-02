"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#SyslogConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.syslog_configuration

SyslogConfigurations: TypeAlias = list[
    "capo_cloudwatch_logs.types.syslog_configuration.SyslogConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SyslogConfigurations:
    import capo_cloudwatch_logs.types.syslog_configuration

    out: SyslogConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.syslog_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
