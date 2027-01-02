"""Generated from Smithy shape ``com.amazonaws.finspace#KxClusterCodeDeploymentStrategy``."""

from typing import Literal, TypeAlias

KxClusterCodeDeploymentStrategy: TypeAlias = Literal[
    "NO_RESTART",
    "ROLLING",
    "FORCE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KxClusterCodeDeploymentStrategy) -> str:
    return value
