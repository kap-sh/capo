"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#OrchestrationType``."""

from typing import Literal, TypeAlias

OrchestrationType: TypeAlias = Literal[
    "DEFAULT",
    "CUSTOM_ORCHESTRATION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrchestrationType) -> str:
    return value
