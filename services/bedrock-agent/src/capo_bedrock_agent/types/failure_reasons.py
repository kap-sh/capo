"""Generated from Smithy shape ``com.amazonaws.bedrockagent#FailureReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.failure_reason

FailureReasons: TypeAlias = list[
    "capo_bedrock_agent.types.failure_reason.FailureReason"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailureReasons:
    return [item for item in data if item is not None]
