"""Generated from Smithy shape ``com.amazonaws.inspector#AgentIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.agent_id

AgentIdList: TypeAlias = list["capo_inspector.types.agent_id.AgentId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgentIdList) -> list:
    return list(value)
