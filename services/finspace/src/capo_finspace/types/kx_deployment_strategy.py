"""Generated from Smithy shape ``com.amazonaws.finspace#KxDeploymentStrategy``."""

from typing import Literal, TypeAlias

KxDeploymentStrategy: TypeAlias = Literal[
    "NO_RESTART",
    "ROLLING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KxDeploymentStrategy) -> str:
    return value
