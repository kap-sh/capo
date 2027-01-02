"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderParameterTypeName``."""

from typing import Literal, TypeAlias, cast

PolicyInformationProviderParameterTypeName: TypeAlias = Literal[
    "string",
    "integer",
    "long",
    "bool",
    "decimal",
    "set",
    "record",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PolicyInformationProviderParameterTypeName:
    return cast(PolicyInformationProviderParameterTypeName, data)
