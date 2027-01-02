"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunChangeState``."""

from typing import Literal, TypeAlias, cast

DryRunChangeState: TypeAlias = Literal[
    "ADDED",
    "REMOVED",
    "UPDATED",
    "NO_CHANGES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DryRunChangeState) -> str:
    return value


def _deserialize_json(data: str) -> DryRunChangeState:
    return cast(DryRunChangeState, data)
