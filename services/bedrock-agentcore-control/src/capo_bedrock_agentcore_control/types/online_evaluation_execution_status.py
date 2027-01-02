"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#OnlineEvaluationExecutionStatus``."""

from typing import Literal, TypeAlias, cast

OnlineEvaluationExecutionStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OnlineEvaluationExecutionStatus) -> str:
    return value


def _deserialize_json(data: str) -> OnlineEvaluationExecutionStatus:
    return cast(OnlineEvaluationExecutionStatus, data)
