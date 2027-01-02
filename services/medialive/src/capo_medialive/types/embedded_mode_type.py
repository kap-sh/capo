"""Generated from Smithy shape ``com.amazonaws.medialive#EmbeddedModeType``."""

from typing import Literal, TypeAlias, cast

"""Controls what the embedded encoder generates. - "embedded_608_only": CEA-608 CC pairs only - "embedded_708_only": CEA-708 service blocks only - "embedded_608_and_708": Both 608 and 708"""
EmbeddedModeType: TypeAlias = Literal[
    "EMBEDDED_608_AND_708",
    "EMBEDDED_608_ONLY",
    "EMBEDDED_708_ONLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmbeddedModeType) -> str:
    return value


def _deserialize_json(data: str) -> EmbeddedModeType:
    return cast(EmbeddedModeType, data)
