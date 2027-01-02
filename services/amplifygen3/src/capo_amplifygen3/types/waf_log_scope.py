"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafLogScope``."""

from typing import Literal, TypeAlias, cast

WafLogScope: TypeAlias = Literal[
    "ALL_REQUESTS",
    "BLOCKED_ONLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WafLogScope) -> str:
    return value


def _deserialize_json(data: str) -> WafLogScope:
    return cast(WafLogScope, data)
