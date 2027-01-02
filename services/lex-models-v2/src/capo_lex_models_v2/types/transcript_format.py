"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TranscriptFormat``."""

from typing import Literal, TypeAlias, cast

TranscriptFormat: TypeAlias = Literal["Lex",]


# --- restJson1 ser/de ---
def _serialize_json(value: TranscriptFormat) -> str:
    return value


def _deserialize_json(data: str) -> TranscriptFormat:
    return cast(TranscriptFormat, data)
