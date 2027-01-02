"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#SecurityGroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.security_group_id

SecurityGroupIds: TypeAlias = list[
    "capo_opensearchserverless.types.security_group_id.SecurityGroupId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SecurityGroupIds) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> SecurityGroupIds:
    return [item for item in data if item is not None]
