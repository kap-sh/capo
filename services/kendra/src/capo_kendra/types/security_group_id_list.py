"""Generated from Smithy shape ``com.amazonaws.kendra#SecurityGroupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.vpc_security_group_id

SecurityGroupIdList: TypeAlias = list[
    "capo_kendra.types.vpc_security_group_id.VpcSecurityGroupId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SecurityGroupIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SecurityGroupIdList:
    return [item for item in data if item is not None]
