"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgentCollaboration``."""

from typing import Literal, TypeAlias

AgentCollaboration: TypeAlias = Literal[
    "SUPERVISOR",
    "SUPERVISOR_ROUTER",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentCollaboration) -> str:
    return value
