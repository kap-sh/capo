"""Generated from Smithy shape ``com.amazonaws.appmonetization#ComparablesOptIn``."""

from typing import Literal, TypeAlias

"""The developer's answer to whether comparable apps' public prices may be used."""
ComparablesOptIn: TypeAlias = Literal[
    "OPTED_IN",
    "OPTED_OUT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComparablesOptIn) -> str:
    return value
