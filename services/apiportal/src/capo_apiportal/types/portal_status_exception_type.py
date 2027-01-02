"""Generated from Smithy shape ``com.amazonaws.apiportal#PortalStatusExceptionType``."""

from typing import Literal, TypeAlias, cast

"""Treat any unrecognized value as INTERNAL_FAILURE."""
PortalStatusExceptionType: TypeAlias = Literal[
    "INTERNAL_FAILURE",
    "UNSHARED_PRODUCT_EXCEPTION",
    "CLOUDFRONT_DOMAIN_IN_USE",
    "MISSING_CLOUDFRONT_PERMISSIONS",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PortalStatusExceptionType:
    return cast(PortalStatusExceptionType, data)
