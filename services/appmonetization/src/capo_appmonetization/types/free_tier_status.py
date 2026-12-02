"""Generated from Smithy shape ``com.amazonaws.appmonetization#FreeTierStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether a Free plan is included, and if not, what is suggested instead."""
FreeTierStatus: TypeAlias = Literal[
    "INCLUDED",
    "TRIAL_SUGGESTED",
    "NOT_INCLUDED",
]


# --- restJson1 ser/de ---
def serialize_json(value: FreeTierStatus) -> str:
    return value


def deserialize_json(data: str) -> FreeTierStatus:
    return cast(FreeTierStatus, data)
