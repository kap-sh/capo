"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DomainStatusReasonCode``."""

from typing import Literal, TypeAlias, cast

DomainStatusReasonCode: TypeAlias = Literal[
    "CERTIFICATE_VALIDATION_TIMEOUT",
    "DNS_VALIDATION_TIMEOUT",
    "OWNERSHIP_VALIDATION_TIMEOUT",
    "NS_DELEGATION_TIMEOUT",
    "CAA_RECORD_BLOCKED",
    "ALIAS_NOT_FOUND",
    "CLOUDFRONT_LIMIT_EXCEEDED",
    "CERTIFICATE_ISSUANCE_FAILED",
    "CLOUDFRONT_CONFIGURATION_FAILED",
    "CLOUDFRONT_UPDATE_FAILED",
    "CLOUDFRONT_CLEANUP_FAILED",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: DomainStatusReasonCode) -> str:
    return value


def deserialize_json(data: str) -> DomainStatusReasonCode:
    return cast(DomainStatusReasonCode, data)
