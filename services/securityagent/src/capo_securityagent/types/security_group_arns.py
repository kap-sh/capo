"""Generated from Smithy shape ``com.amazonaws.securityagent#SecurityGroupArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.security_group_arn

SecurityGroupArns: TypeAlias = list[
    "capo_securityagent.types.security_group_arn.SecurityGroupArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupArns) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroupArns:
    return [item for item in data if item is not None]
