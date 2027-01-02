"""Generated from Smithy shape ``com.amazonaws.continuum#EnforcementMode``."""

from typing import Literal, TypeAlias, cast

"""<p>The enforcement mode that applied to a decision.</p>"""
EnforcementMode: TypeAlias = Literal[
    "NONE",
    "AUDIT",
    "ENFORCE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> EnforcementMode:
    return cast(EnforcementMode, data)
