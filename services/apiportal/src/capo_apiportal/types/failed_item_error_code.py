"""Generated from Smithy shape ``com.amazonaws.apiportal#FailedItemErrorCode``."""

from typing import Literal, TypeAlias, cast

"""Machine-readable reason a Managed API ID couldn't be processed in a batch call. Clients should key retry logic off this enum rather than parsing errorMessage."""
FailedItemErrorCode: TypeAlias = Literal[
    "MANAGED_API_NOT_FOUND",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: FailedItemErrorCode) -> str:
    return value


def deserialize_json(data: str) -> FailedItemErrorCode:
    return cast(FailedItemErrorCode, data)
