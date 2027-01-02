"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryFilterName``."""

from typing import Literal, TypeAlias

RegistryFilterName: TypeAlias = Literal[
    "status",
    "discoveryConfiguration.authorizerType",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryFilterName) -> str:
    return value
