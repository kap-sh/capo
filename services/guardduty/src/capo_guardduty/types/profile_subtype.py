"""Generated from Smithy shape ``com.amazonaws.guardduty#ProfileSubtype``."""

from typing import Literal, TypeAlias, cast

ProfileSubtype: TypeAlias = Literal[
    "FREQUENT",
    "INFREQUENT",
    "UNSEEN",
    "RARE",
    "COUNT",
    "AVERAGE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ProfileSubtype:
    return cast(ProfileSubtype, data)
