"""Generated from Smithy shape ``com.amazonaws.bedrockagent#FlowNodeInputCategory``."""

from typing import Literal, TypeAlias, cast

FlowNodeInputCategory: TypeAlias = Literal[
    "LoopCondition",
    "ReturnValueToLoopStart",
    "ExitLoop",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FlowNodeInputCategory) -> str:
    return value


def _deserialize_json(data: str) -> FlowNodeInputCategory:
    return cast(FlowNodeInputCategory, data)
