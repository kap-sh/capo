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
def serialize_json(value: PolicyInformationProviderParameterTypeName) -> str:
    return value


def deserialize_json(data: str) -> PolicyInformationProviderParameterTypeName:
    return cast(PolicyInformationProviderParameterTypeName, data)
