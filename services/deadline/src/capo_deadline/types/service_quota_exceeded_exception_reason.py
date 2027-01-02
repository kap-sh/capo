"""Generated from Smithy shape ``com.amazonaws.deadline#ServiceQuotaExceededExceptionReason``."""

from typing import Literal, TypeAlias, cast

ServiceQuotaExceededExceptionReason: TypeAlias = Literal[
    "SERVICE_QUOTA_EXCEEDED_EXCEPTION",
    "KMS_KEY_LIMIT_EXCEEDED",
    "DEPENDENCY_LIMIT_EXCEEDED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ServiceQuotaExceededExceptionReason:
    return cast(ServiceQuotaExceededExceptionReason, data)
