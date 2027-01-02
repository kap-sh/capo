"""Generated from Smithy shape ``com.amazonaws.finspace#RuleAction``."""

from typing import Literal, TypeAlias, cast

RuleAction: TypeAlias = Literal[
    "allow",
    "deny",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleAction) -> str:
    return value


def _deserialize_json(data: str) -> RuleAction:
    return cast(RuleAction, data)
