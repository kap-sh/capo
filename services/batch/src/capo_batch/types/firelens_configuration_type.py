"""Generated from Smithy shape ``com.amazonaws.batch#FirelensConfigurationType``."""

from typing import Literal, TypeAlias, cast

FirelensConfigurationType: TypeAlias = Literal[
    "fluentd",
    "fluentbit",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FirelensConfigurationType) -> str:
    return value


def _deserialize_json(data: str) -> FirelensConfigurationType:
    return cast(FirelensConfigurationType, data)
