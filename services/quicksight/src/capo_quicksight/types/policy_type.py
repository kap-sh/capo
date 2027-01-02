"""Generated from Smithy shape ``com.amazonaws.quicksight#PolicyType``."""

from typing import Literal, TypeAlias

"""<p>The type of a governance policy.</p>"""
PolicyType: TypeAlias = Literal[
    "LIMITS_PROFILE",
    "CUSTOM_PERMISSIONS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyType) -> str:
    return value
