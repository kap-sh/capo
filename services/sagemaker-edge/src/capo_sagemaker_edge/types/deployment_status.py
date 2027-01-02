"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#DeploymentStatus``."""

from typing import Literal, TypeAlias

DeploymentStatus: TypeAlias = Literal[
    "SUCCESS",
    "FAIL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentStatus) -> str:
    return value
