"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#OnBehalfOfClientAuthenticationMethod``."""

from typing import Literal, TypeAlias, cast

OnBehalfOfClientAuthenticationMethod: TypeAlias = Literal["NO_CLIENT",]


# --- restJson1 ser/de ---
def _serialize_json(value: OnBehalfOfClientAuthenticationMethod) -> str:
    return value


def _deserialize_json(data: str) -> OnBehalfOfClientAuthenticationMethod:
    return cast(OnBehalfOfClientAuthenticationMethod, data)
