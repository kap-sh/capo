"""Generated from Smithy shape ``com.amazonaws.credentialbroker#Audiences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker.types.audience_value

Audiences: TypeAlias = list["capo_credentialbroker.types.audience_value.AudienceValue"]


# --- restJson1 ser/de ---
def serialize_json(value: Audiences) -> list:
    return list(value)


def deserialize_json(data: list) -> Audiences:
    return [item for item in data if item is not None]
