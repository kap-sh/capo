"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ResponseInterceptionMode``."""

from typing import Literal, TypeAlias, cast

ResponseInterceptionMode: TypeAlias = Literal[
    "BUFFERED",
    "STREAM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResponseInterceptionMode) -> str:
    return value


def _deserialize_json(data: str) -> ResponseInterceptionMode:
    return cast(ResponseInterceptionMode, data)
