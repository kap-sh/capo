"""Generated from Smithy shape ``com.amazonaws.appconfig#DeploymentType``."""

from typing import Literal, TypeAlias, cast

DeploymentType: TypeAlias = Literal[
    "USER",
    "MANAGED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DeploymentType:
    return cast(DeploymentType, data)
