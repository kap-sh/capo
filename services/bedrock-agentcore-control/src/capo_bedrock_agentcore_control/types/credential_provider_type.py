"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CredentialProviderType``."""

from typing import Literal, TypeAlias, cast

CredentialProviderType: TypeAlias = Literal[
    "GATEWAY_IAM_ROLE",
    "OAUTH",
    "API_KEY",
    "CALLER_IAM_CREDENTIALS",
    "JWT_PASSTHROUGH",
    "JWT_SVID",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CredentialProviderType) -> str:
    return value


def _deserialize_json(data: str) -> CredentialProviderType:
    return cast(CredentialProviderType, data)
