"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentAliasRoutingMode``."""

from typing import Literal, TypeAlias, cast

EnvironmentAliasRoutingMode: TypeAlias = Literal[
    "AUTO_ROUTE_TO_LATEST",
    "MANUAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentAliasRoutingMode) -> str:
    return value


def _deserialize_json(data: str) -> EnvironmentAliasRoutingMode:
    return cast(EnvironmentAliasRoutingMode, data)
