"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#FailureHandlingPolicy``."""

from typing import Literal, TypeAlias, cast

FailureHandlingPolicy: TypeAlias = Literal[
    "ROLLBACK_ON_FAILURE",
    "DO_NOTHING",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> FailureHandlingPolicy:
    return cast(FailureHandlingPolicy, data)
