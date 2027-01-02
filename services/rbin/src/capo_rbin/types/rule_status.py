"""Generated from Smithy shape ``com.amazonaws.rbin#RuleStatus``."""

from typing import Literal, TypeAlias, cast

RuleStatus: TypeAlias = Literal[
    "pending",
    "available",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RuleStatus:
    return cast(RuleStatus, data)
