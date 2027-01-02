"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ActorTokenContent``."""

from typing import Literal, TypeAlias, cast

ActorTokenContent: TypeAlias = Literal[
    "NONE",
    "M2M",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ActorTokenContent) -> str:
    return value


def _deserialize_json(data: str) -> ActorTokenContent:
    return cast(ActorTokenContent, data)
