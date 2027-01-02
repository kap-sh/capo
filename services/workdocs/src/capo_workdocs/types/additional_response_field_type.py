"""Generated from Smithy shape ``com.amazonaws.workdocs#AdditionalResponseFieldType``."""

from typing import Literal, TypeAlias

AdditionalResponseFieldType: TypeAlias = Literal["WEBURL",]


# --- restJson1 ser/de ---
def _serialize_json(value: AdditionalResponseFieldType) -> str:
    return value
