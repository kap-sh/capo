"""Generated from Smithy shape ``com.amazonaws.backupexternal#ServiceQuotaResourceType``."""

from typing import Literal, TypeAlias, cast

"""Types of resource a ServiceQuotaExceededException's ResourceId can identify."""
ServiceQuotaResourceType: TypeAlias = Literal["ACCOUNT",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ServiceQuotaResourceType:
    return cast(ServiceQuotaResourceType, data)
