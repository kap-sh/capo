"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentTriggerEvent``."""

from typing import Literal, TypeAlias, cast

DeploymentTriggerEvent: TypeAlias = Literal[
    "PUSH",
    "PULL_REQUEST",
    "FORK_PULL_REQUEST",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentTriggerEvent) -> str:
    return value


def _deserialize_json(data: str) -> DeploymentTriggerEvent:
    return cast(DeploymentTriggerEvent, data)
