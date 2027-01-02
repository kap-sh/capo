"""Generated from Smithy shape ``com.amazonaws.iot#ThingConnectivityIndexingMode``."""

from typing import Literal, TypeAlias, cast

ThingConnectivityIndexingMode: TypeAlias = Literal[
    "OFF",
    "STATUS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ThingConnectivityIndexingMode) -> str:
    return value


def _deserialize_json(data: str) -> ThingConnectivityIndexingMode:
    return cast(ThingConnectivityIndexingMode, data)
