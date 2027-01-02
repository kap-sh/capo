"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetConfigurationSource``."""

from typing import Literal, TypeAlias, cast

ResourceTargetConfigurationSource: TypeAlias = Literal[
    "PROVIDER",
    "TARGET",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetConfigurationSource) -> str:
    return value


def _deserialize_json(data: str) -> ResourceTargetConfigurationSource:
    return cast(ResourceTargetConfigurationSource, data)
