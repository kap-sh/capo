"""Generated from Smithy shape ``com.amazonaws.continuum#EnforcementMode``."""

from typing import Literal, TypeAlias, cast

"""<p>The enforcement mode that applied to a decision.</p>"""
EnforcementMode: TypeAlias = Literal[
    "NONE",
    "AUDIT",
    "ENFORCE",
]


# --- restJson1 ser/de ---
def serialize_json(value: EnforcementMode) -> str:
    return value


def deserialize_json(data: str) -> EnforcementMode:
    return cast(EnforcementMode, data)
