"""Generated from Smithy shape ``com.amazonaws.endusermessaging#CodeType``."""

from typing import Literal, TypeAlias, cast

"""<p>The characters that a verification code can contain.</p>"""
CodeType: TypeAlias = Literal[
    "NUMERIC",
    "ALPHA",
    "ALPHANUMERIC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CodeType) -> str:
    return value


def _deserialize_json(data: str) -> CodeType:
    return cast(CodeType, data)
