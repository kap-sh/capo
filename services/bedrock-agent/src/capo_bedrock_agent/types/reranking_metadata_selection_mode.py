"""Generated from Smithy shape ``com.amazonaws.bedrockagent#RerankingMetadataSelectionMode``."""

from typing import Literal, TypeAlias, cast

RerankingMetadataSelectionMode: TypeAlias = Literal[
    "SELECTIVE",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RerankingMetadataSelectionMode) -> str:
    return value


def _deserialize_json(data: str) -> RerankingMetadataSelectionMode:
    return cast(RerankingMetadataSelectionMode, data)
