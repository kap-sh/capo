"""Generated from Smithy shape ``com.amazonaws.lambda#ThrottleReason``."""

from typing import Literal, TypeAlias, cast

ThrottleReason: TypeAlias = Literal[
    "ConcurrentInvocationLimitExceeded",
    "FunctionInvocationRateLimitExceeded",
    "ReservedFunctionConcurrentInvocationLimitExceeded",
    "ReservedFunctionInvocationRateLimitExceeded",
    "CallerRateLimitExceeded",
    "ConcurrentSnapshotCreateLimitExceeded",
    "ConcurrentJobLimitExceeded",
]


# --- restJson1 ser/de ---
def serialize_json(value: ThrottleReason) -> str:
    return value


def deserialize_json(data: str) -> ThrottleReason:
    return cast(ThrottleReason, data)
