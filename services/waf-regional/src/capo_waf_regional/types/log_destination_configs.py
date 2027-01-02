"""Generated from Smithy shape ``com.amazonaws.wafregional#LogDestinationConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.resource_arn

LogDestinationConfigs: TypeAlias = list[
    "capo_waf_regional.types.resource_arn.ResourceArn"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LogDestinationConfigs) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> LogDestinationConfigs:
    return [item for item in data if item is not None]
