"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#ShaderCacheStatus``."""

from typing import Literal, TypeAlias, cast

ShaderCacheStatus: TypeAlias = Literal[
    "INITIALIZED",
    "PROCESSING",
    "READY",
    "DELETING",
    "ERROR",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ShaderCacheStatus:
    return cast(ShaderCacheStatus, data)
