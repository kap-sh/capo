"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ConflictExceptionReason``."""

from typing import Literal, TypeAlias, cast

"""Identifies the kind of state conflict that caused the request to be rejected. New values may be added over time, so treat an unrecognized value as a generic conflict and rely on `message`."""
ConflictExceptionReason: TypeAlias = Literal[
    "RESOURCE_ALREADY_EXISTS",
    "CONCURRENT_MODIFICATION",
    "RESOURCE_STATE_CONFLICT",
    "KEY_TRANSITION_IN_PROGRESS",
    "SESSION_STATE_CONFLICT",
]


# --- restJson1 ser/de ---
def serialize_json(value: ConflictExceptionReason) -> str:
    return value


def deserialize_json(data: str) -> ConflictExceptionReason:
    return cast(ConflictExceptionReason, data)
