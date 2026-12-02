"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ProviderStatus``."""

from typing import Literal, TypeAlias, cast

"""Lifecycle status of a credential provider. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the provider reaches `READY` or `FAILED` on its own. Poll `GetCredentialProvider` to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error."""
ProviderStatus: TypeAlias = Literal[
    "CREATING",
    "UPDATING",
    "DELETING",
    "READY",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ProviderStatus) -> str:
    return value


def deserialize_json(data: str) -> ProviderStatus:
    return cast(ProviderStatus, data)
