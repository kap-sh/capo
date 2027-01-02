"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#RegistryRecordOAuthGrantType``."""

from typing import Literal, TypeAlias, cast

RegistryRecordOAuthGrantType: TypeAlias = Literal["CLIENT_CREDENTIALS",]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordOAuthGrantType) -> str:
    return value


def _deserialize_json(data: str) -> RegistryRecordOAuthGrantType:
    return cast(RegistryRecordOAuthGrantType, data)
