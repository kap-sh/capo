"""Generated from Smithy shape ``com.amazonaws.cloudextensions#FormatType``."""

from typing import Literal, TypeAlias, cast

"""Named format constraints for string settings."""
FormatType: TypeAlias = Literal[
    "arn",
    "filepath",
]


# --- restJson1 ser/de ---
def serialize_json(value: FormatType) -> str:
    return value


def deserialize_json(data: str) -> FormatType:
    return cast(FormatType, data)
