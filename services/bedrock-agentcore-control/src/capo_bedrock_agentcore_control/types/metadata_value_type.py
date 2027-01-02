"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#MetadataValueType``."""

from typing import Literal, TypeAlias, cast

MetadataValueType: TypeAlias = Literal[
    "STRING",
    "STRINGLIST",
    "NUMBER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetadataValueType) -> str:
    return value


def _deserialize_json(data: str) -> MetadataValueType:
    return cast(MetadataValueType, data)
