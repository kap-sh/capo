"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PublishableKeyAction``."""

from typing import Literal, TypeAlias

PublishableKeyAction: TypeAlias = Literal[
    "REUSE",
    "CREATE_NEW",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PublishableKeyAction) -> str:
    return value
