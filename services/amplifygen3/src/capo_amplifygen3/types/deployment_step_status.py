"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentStepStatus``."""

from typing import Literal, TypeAlias, cast

DeploymentStepStatus: TypeAlias = Literal[
    "NOT_STARTED",
    "IN_PROGRESS",
    "SUCCEEDED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DeploymentStepStatus:
    return cast(DeploymentStepStatus, data)
