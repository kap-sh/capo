"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ComponentDependencyType``."""

from typing import Literal, TypeAlias

ComponentDependencyType: TypeAlias = Literal[
    "HARD",
    "SOFT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentDependencyType) -> str:
    return value
