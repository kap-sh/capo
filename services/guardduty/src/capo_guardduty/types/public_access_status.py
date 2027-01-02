"""Generated from Smithy shape ``com.amazonaws.guardduty#PublicAccessStatus``."""

from typing import Literal, TypeAlias, cast

PublicAccessStatus: TypeAlias = Literal[
    "BLOCKED",
    "ALLOWED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PublicAccessStatus:
    return cast(PublicAccessStatus, data)
