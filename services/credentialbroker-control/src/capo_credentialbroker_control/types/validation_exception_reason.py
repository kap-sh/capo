"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

"""Identifies which validation check a request failed. New values may be added over time, so treat an unrecognized value as a generic validation failure and rely on `message` for detail."""
ValidationExceptionReason: TypeAlias = Literal[
    "MISSING_REQUIRED_FIELD",
    "INVALID_FIELD_VALUE",
    "INVALID_SECRET_REFERENCE",
    "FIELD_COMBINATION_INVALID",
    "UNSUPPORTED_CONFIGURATION",
    "IMMUTABLE_FIELD_CHANGE",
    "IDEMPOTENT_PARAMETER_MISMATCH",
    "INVALID_IDENTITY_CENTER_INSTANCE_REFERENCE",
    "KMS_KEY_NOT_FOUND",
    "KMS_KEY_DISABLED",
    "KMS_KEY_INVALID_STATE",
    "KMS_KEY_INVALID_USAGE",
    "INVALID_DISCOVERY_METADATA",
    "INVALID_IDP_RESPONSE",
    "SESSION_BINDING_URL_NOT_ALLOWED",
    "GRANT_TYPE_NOT_ALLOWED",
    "EXTERNAL_IDP_UNAVAILABLE",
]


# --- restJson1 ser/de ---
def serialize_json(value: ValidationExceptionReason) -> str:
    return value


def deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
