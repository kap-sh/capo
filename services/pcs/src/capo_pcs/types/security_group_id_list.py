"""Generated from Smithy shape ``com.amazonaws.pcs#SecurityGroupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pcs.types.security_group_id

SecurityGroupIdList: TypeAlias = list[
    "capo_pcs.types.security_group_id.SecurityGroupId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SecurityGroupIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> SecurityGroupIdList:
    return [item for item in data if item is not None]
