"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#AccessDeniedReason``."""

from typing import Literal, TypeAlias, cast

"""Identifies what denied the request. New values may be added over time, so treat an unrecognized value as a generic authorization failure and rely on `message` for detail."""
AccessDeniedReason: TypeAlias = Literal[
    "SECRET_ACCESS_DENIED",
    "IDENTITY_CENTER_ACCESS_DENIED",
    "KMS_KEY_ACCESS_DENIED",
    "IDENTITY_CENTER_GRANT_MISSING",
    "IDENTITY_CENTER_SESSION_EXPIRED",
    "EXTERNAL_IDP_INVALID_REQUEST",
    "EXTERNAL_IDP_INVALID_CLIENT",
    "EXTERNAL_IDP_UNAUTHORIZED_CLIENT",
    "EXTERNAL_IDP_INVALID_GRANT",
    "EXTERNAL_IDP_UNSUPPORTED_GRANT_TYPE",
    "EXTERNAL_IDP_INVALID_SCOPE",
    "EXTERNAL_IDP_INVALID_TARGET",
    "EXTERNAL_IDP_REQUEST_DENIED",
    "IDENTITY_CENTER_SESSION_ACCESS_DENIED",
    "SESSION_BINDING_IDENTITY_MISMATCH",
    "SUBJECT_TOKEN_MISSING",
]


# --- restJson1 ser/de ---
def serialize_json(value: AccessDeniedReason) -> str:
    return value


def deserialize_json(data: str) -> AccessDeniedReason:
    return cast(AccessDeniedReason, data)
