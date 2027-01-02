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
def _deserialize_json(data: str) -> ThrottleReason:
    return cast(ThrottleReason, data)
