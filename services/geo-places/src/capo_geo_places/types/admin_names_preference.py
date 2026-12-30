"""Generated from Smithy shape ``com.amazonaws.geoplaces#AdminNamesPreference``."""

from typing import Literal, TypeAlias, cast

AdminNamesPreference: TypeAlias = Literal[
    "Alternative",
    "Primary",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> AdminNamesPreference:
    return cast(AdminNamesPreference, data)
