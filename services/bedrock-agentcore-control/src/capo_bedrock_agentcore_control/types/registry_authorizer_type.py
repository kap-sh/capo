"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#RegistryAuthorizerType``."""

from typing import Literal, TypeAlias, cast

RegistryAuthorizerType: TypeAlias = Literal[
    "CUSTOM_JWT",
    "AWS_IAM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryAuthorizerType) -> str:
    return value


def _deserialize_json(data: str) -> RegistryAuthorizerType:
    return cast(RegistryAuthorizerType, data)
