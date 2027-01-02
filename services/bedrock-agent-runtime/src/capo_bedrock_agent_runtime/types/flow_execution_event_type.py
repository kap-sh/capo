"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowExecutionEventType``."""

from typing import Literal, TypeAlias

FlowExecutionEventType: TypeAlias = Literal[
    "Node",
    "Flow",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FlowExecutionEventType) -> str:
    return value
