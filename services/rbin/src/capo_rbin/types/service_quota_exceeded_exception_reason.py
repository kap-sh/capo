"""Generated from Smithy shape ``com.amazonaws.rbin#ServiceQuotaExceededExceptionReason``."""

from typing import Literal, TypeAlias, cast

ServiceQuotaExceededExceptionReason: TypeAlias = Literal["SERVICE_QUOTA_EXCEEDED",]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> ServiceQuotaExceededExceptionReason:
    return cast(ServiceQuotaExceededExceptionReason, data)
