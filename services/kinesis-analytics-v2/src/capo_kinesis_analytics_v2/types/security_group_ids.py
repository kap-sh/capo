"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#SecurityGroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.security_group_id

SecurityGroupIds: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.security_group_id.SecurityGroupId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SecurityGroupIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SecurityGroupIds:
    return [item for item in data if item is not None]
