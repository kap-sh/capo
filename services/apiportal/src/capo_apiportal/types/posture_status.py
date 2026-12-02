"""Generated from Smithy shape ``com.amazonaws.apiportal#PostureStatus``."""

from typing import Literal, TypeAlias, cast

"""Values are spelled exactly as the inventory document stores them, so the same string means the same thing at both layers and no second translation sits between the index and the wire."""
PostureStatus: TypeAlias = Literal[
    "TRUE",
    "FALSE",
    "NOT_APPLICABLE",
    "INSUFFICIENT_DATA",
]


# --- restJson1 ser/de ---
def serialize_json(value: PostureStatus) -> str:
    return value


def deserialize_json(data: str) -> PostureStatus:
    return cast(PostureStatus, data)
