"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#SystemRoleNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.system_role_name

SystemRoleNameList: TypeAlias = list[
    "capo_redshift_serverless.types.system_role_name.SystemRoleName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemRoleNameList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SystemRoleNameList:
    return [item for item in data if item is not None]
