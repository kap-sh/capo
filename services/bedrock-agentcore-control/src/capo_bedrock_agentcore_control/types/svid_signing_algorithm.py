"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SvidSigningAlgorithm``."""

from typing import Literal, TypeAlias, cast

SvidSigningAlgorithm: TypeAlias = Literal[
    "RS256",
    "ES384",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SvidSigningAlgorithm) -> str:
    return value


def _deserialize_json(data: str) -> SvidSigningAlgorithm:
    return cast(SvidSigningAlgorithm, data)
