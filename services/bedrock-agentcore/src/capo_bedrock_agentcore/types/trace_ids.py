"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#TraceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.trace_id

TraceIds: TypeAlias = list["capo_bedrock_agentcore.types.trace_id.TraceId"]


# --- restJson1 ser/de ---
def _serialize_json(value: TraceIds) -> list:
    return list(value)
