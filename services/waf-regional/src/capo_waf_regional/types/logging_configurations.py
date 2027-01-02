"""Generated from Smithy shape ``com.amazonaws.wafregional#LoggingConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.logging_configuration

LoggingConfigurations: TypeAlias = list[
    "capo_waf_regional.types.logging_configuration.LoggingConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LoggingConfigurations:
    import capo_waf_regional.types.logging_configuration

    out: LoggingConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.logging_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
