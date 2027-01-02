"""Generated from Smithy shape ``com.amazonaws.quicksight#GovernedAction``."""

from typing import Literal, TypeAlias, cast

GovernedAction: TypeAlias = Literal[
    "SHARE",
    "PUBLISH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GovernedAction) -> str:
    return value


def _deserialize_json(data: str) -> GovernedAction:
    return cast(GovernedAction, data)
