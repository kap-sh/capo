"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#ServicePrincipalNameStatusReason``."""

from typing import Literal, TypeAlias, cast

ServicePrincipalNameStatusReason: TypeAlias = Literal[
    "DIRECTORY_ACCESS_DENIED",
    "DIRECTORY_NOT_REACHABLE",
    "DIRECTORY_RESOURCE_NOT_FOUND",
    "SPN_EXISTS_ON_DIFFERENT_AD_OBJECT",
    "SPN_LIMIT_EXCEEDED",
    "INTERNAL_FAILURE",
    "DIRECTORY_NOT_ACTIVE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ServicePrincipalNameStatusReason:
    return cast(ServicePrincipalNameStatusReason, data)
