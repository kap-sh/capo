"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentFilterKey``."""

from typing import Literal, TypeAlias

DeploymentFilterKey: TypeAlias = Literal[
    "WORKLOAD_NAME",
    "DEPLOYMENT_STATUS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentFilterKey) -> str:
    return value
