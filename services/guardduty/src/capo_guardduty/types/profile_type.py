"""Generated from Smithy shape ``com.amazonaws.guardduty#ProfileType``."""

from typing import Literal, TypeAlias, cast

ProfileType: TypeAlias = Literal[
    "FREQUENCY",
    "VOLUME",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ProfileType:
    return cast(ProfileType, data)
