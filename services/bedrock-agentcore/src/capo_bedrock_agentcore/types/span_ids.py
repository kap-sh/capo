"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#SpanIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.span_id

SpanIds: TypeAlias = list["capo_bedrock_agentcore.types.span_id.SpanId"]


# --- restJson1 ser/de ---
def _serialize_json(value: SpanIds) -> list:
    return list(value)
