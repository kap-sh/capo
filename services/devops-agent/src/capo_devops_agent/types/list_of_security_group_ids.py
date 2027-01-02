"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListOfSecurityGroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.security_group_id

ListOfSecurityGroupIds: TypeAlias = list[
    "capo_devops_agent.types.security_group_id.SecurityGroupId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfSecurityGroupIds) -> list:
    return list(value)
