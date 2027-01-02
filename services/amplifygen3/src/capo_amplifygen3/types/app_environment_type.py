"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppEnvironmentType``."""

from typing import Literal, TypeAlias

AppEnvironmentType: TypeAlias = Literal[
    "PRODUCTION",
    "PREVIEW",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AppEnvironmentType) -> str:
    return value
