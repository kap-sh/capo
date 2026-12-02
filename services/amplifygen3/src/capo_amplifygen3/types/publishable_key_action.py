"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PublishableKeyAction``."""

from typing import Literal, TypeAlias, cast

PublishableKeyAction: TypeAlias = Literal[
    "REUSE",
    "CREATE_NEW",
]


# --- restJson1 ser/de ---
def serialize_json(value: PublishableKeyAction) -> str:
    return value


def deserialize_json(data: str) -> PublishableKeyAction:
    return cast(PublishableKeyAction, data)
