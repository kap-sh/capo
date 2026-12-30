"""Generated from Smithy shape ``com.amazonaws.datazone#DeploymentType``."""

from typing import Literal, TypeAlias, cast

DeploymentType: TypeAlias = Literal[
    "CREATE",
    "UPDATE",
    "DELETE",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> DeploymentType:
    return cast(DeploymentType, data)
