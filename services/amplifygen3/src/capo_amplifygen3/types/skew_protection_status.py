"""Generated from Smithy shape ``com.amazonaws.amplifygen3#SkewProtectionStatus``."""

from typing import Literal, TypeAlias, cast

SkewProtectionStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SkewProtectionStatus) -> str:
    return value


def _deserialize_json(data: str) -> SkewProtectionStatus:
    return cast(SkewProtectionStatus, data)
