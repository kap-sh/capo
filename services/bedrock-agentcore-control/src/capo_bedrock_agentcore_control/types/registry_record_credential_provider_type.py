"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#RegistryRecordCredentialProviderType``."""

from typing import Literal, TypeAlias, cast

RegistryRecordCredentialProviderType: TypeAlias = Literal[
    "OAUTH",
    "IAM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordCredentialProviderType) -> str:
    return value


def _deserialize_json(data: str) -> RegistryRecordCredentialProviderType:
    return cast(RegistryRecordCredentialProviderType, data)
