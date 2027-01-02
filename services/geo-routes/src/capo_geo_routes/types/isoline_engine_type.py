"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineEngineType``."""

from typing import Literal, TypeAlias

IsolineEngineType: TypeAlias = Literal[
    "Electric",
    "InternalCombustion",
    "PluginHybrid",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IsolineEngineType) -> str:
    return value
