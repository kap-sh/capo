"""Generated from Smithy shape ``com.amazonaws.appmonetization#ComparablesOptIn``."""

from typing import Literal, TypeAlias, cast

"""The developer's answer to whether comparable apps' public prices may be used."""
ComparablesOptIn: TypeAlias = Literal[
    "OPTED_IN",
    "OPTED_OUT",
]


# --- restJson1 ser/de ---
def serialize_json(value: ComparablesOptIn) -> str:
    return value


def deserialize_json(data: str) -> ComparablesOptIn:
    return cast(ComparablesOptIn, data)
