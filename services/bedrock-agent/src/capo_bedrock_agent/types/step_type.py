"""Generated from Smithy shape ``com.amazonaws.bedrockagent#StepType``."""

from typing import Literal, TypeAlias, cast

StepType: TypeAlias = Literal["POST_CHUNKING",]


# --- restJson1 ser/de ---
def _serialize_json(value: StepType) -> str:
    return value


def _deserialize_json(data: str) -> StepType:
    return cast(StepType, data)
