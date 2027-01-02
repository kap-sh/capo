"""Generated from Smithy shape ``com.amazonaws.securityagent#ResourceType``."""

from typing import Literal, TypeAlias

"""<p>Type of resource.</p>"""
ResourceType: TypeAlias = Literal[
    "CODE_REPOSITORY",
    "DOCUMENT",
    "PROJECT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceType) -> str:
    return value
