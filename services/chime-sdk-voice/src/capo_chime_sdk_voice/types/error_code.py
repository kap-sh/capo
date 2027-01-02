"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#ErrorCode``."""

from typing import Literal, TypeAlias, cast

ErrorCode: TypeAlias = Literal[
    "BadRequest",
    "Conflict",
    "Forbidden",
    "NotFound",
    "PreconditionFailed",
    "ResourceLimitExceeded",
    "ServiceFailure",
    "AccessDenied",
    "ServiceUnavailable",
    "Throttled",
    "Throttling",
    "Unauthorized",
    "Unprocessable",
    "VoiceConnectorGroupAssociationsExist",
    "PhoneNumberAssociationsExist",
    "Gone",
    "Validation",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ErrorCode:
    return cast(ErrorCode, data)
