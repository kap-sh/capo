"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#SecurityGroupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.security_group_id

SecurityGroupIdList: TypeAlias = list[
    "capo_redshift_serverless.types.security_group_id.SecurityGroupId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SecurityGroupIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SecurityGroupIdList:
    return [item for item in data if item is not None]
