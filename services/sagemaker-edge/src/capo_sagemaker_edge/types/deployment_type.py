"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#DeploymentType``."""

from typing import Literal, TypeAlias, cast

DeploymentType: TypeAlias = Literal["Model",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DeploymentType:
    return cast(DeploymentType, data)
