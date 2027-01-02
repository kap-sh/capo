"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ProviderType``."""

from typing import Literal, TypeAlias, cast

"""The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time."""
ProviderType: TypeAlias = Literal[
    "OAUTH",
    "API_KEY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProviderType) -> str:
    return value


def _deserialize_json(data: str) -> ProviderType:
    return cast(ProviderType, data)
