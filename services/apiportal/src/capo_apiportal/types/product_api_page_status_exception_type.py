"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductApiPageStatusExceptionType``."""

from typing import Literal, TypeAlias, cast

"""treat any unrecognized value as INTERNAL_FAILURE."""
ProductApiPageStatusExceptionType: TypeAlias = Literal[
    "INTERNAL_FAILURE",
    "RESOURCE_DELETED",
    "MEMBER_LEFT_ORG",
]


# --- restJson1 ser/de ---
def serialize_json(value: ProductApiPageStatusExceptionType) -> str:
    return value


def deserialize_json(data: str) -> ProductApiPageStatusExceptionType:
    return cast(ProductApiPageStatusExceptionType, data)
