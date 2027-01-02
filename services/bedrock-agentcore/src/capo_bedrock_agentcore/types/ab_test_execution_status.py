"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ABTestExecutionStatus``."""

from typing import Literal, TypeAlias, cast

ABTestExecutionStatus: TypeAlias = Literal[
    "PAUSED",
    "RUNNING",
    "STOPPED",
    "NOT_STARTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ABTestExecutionStatus) -> str:
    return value


def _deserialize_json(data: str) -> ABTestExecutionStatus:
    return cast(ABTestExecutionStatus, data)
