"""Generated from Smithy shape ``com.amazonaws.appmonetization#AppStatus``."""

from typing import Literal, TypeAlias, cast

"""Lifecycle status of an app."""
AppStatus: TypeAlias = Literal[
    "ACTIVE",
    "DELETED",
]


# --- restJson1 ser/de ---
def serialize_json(value: AppStatus) -> str:
    return value


def deserialize_json(data: str) -> AppStatus:
    return cast(AppStatus, data)
