"""Generated from Smithy shape ``com.amazonaws.backupexternal#ServiceQuotaResourceType``."""

from typing import Literal, TypeAlias, cast

"""Types of resource a ServiceQuotaExceededException's ResourceId can identify."""
ServiceQuotaResourceType: TypeAlias = Literal["ACCOUNT",]


# --- restJson1 ser/de ---
def serialize_json(value: ServiceQuotaResourceType) -> str:
    return value


def deserialize_json(data: str) -> ServiceQuotaResourceType:
    return cast(ServiceQuotaResourceType, data)
