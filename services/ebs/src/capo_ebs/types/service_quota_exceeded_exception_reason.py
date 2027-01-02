"""Generated from Smithy shape ``com.amazonaws.ebs#ServiceQuotaExceededExceptionReason``."""

from typing import Literal, TypeAlias, cast

ServiceQuotaExceededExceptionReason: TypeAlias = Literal[
    "DEPENDENCY_SERVICE_QUOTA_EXCEEDED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ServiceQuotaExceededExceptionReason:
    return cast(ServiceQuotaExceededExceptionReason, data)
