"""Generated from Smithy shape ``com.amazonaws.qbusiness#OrchestrationControl``."""

from typing import Literal, TypeAlias, cast

OrchestrationControl: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrchestrationControl) -> str:
    return value


def _deserialize_json(data: str) -> OrchestrationControl:
    return cast(OrchestrationControl, data)
