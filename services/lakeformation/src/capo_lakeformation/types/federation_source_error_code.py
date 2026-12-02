"""Generated from Smithy shape ``com.amazonaws.lakeformation#FederationSourceErrorCode``."""

from typing import Literal, TypeAlias, cast

FederationSourceErrorCode: TypeAlias = Literal[
    "AccessDeniedException",
    "ThrottlingException",
    "InvalidInputException",
    "InvalidResponseException",
    "EntityNotFoundException",
    "OperationNotSupportedException",
    "InternalServiceException",
]


# --- restJson1 ser/de ---
def serialize_json(value: FederationSourceErrorCode) -> str:
    return value


def deserialize_json(data: str) -> FederationSourceErrorCode:
    return cast(FederationSourceErrorCode, data)
