"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListOfSubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.subnet_id

ListOfSubnetIds: TypeAlias = list["capo_devops_agent.types.subnet_id.SubnetId"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfSubnetIds) -> list:
    return list(value)
