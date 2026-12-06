"""Generated from Smithy shape ``com.amazonaws.networkmanager#ErrorReasonCode``."""

from typing import Literal, TypeAlias, cast

ErrorReasonCode: TypeAlias = Literal[
    "SCOPE_OWNER_NOT_ORGANIZATION_MEMBER",
    "SCOPE_OWNER_NOT_NETWORK_MANAGER_DELEGATED_ADMINISTRATOR",
    "NETWORK_MANAGER_SERVICE_ACCESS_NOT_ENABLED",
    "NETWORK_SECURITY_ANALYSIS_SERVICE_ACCESS_NOT_ENABLED",
    "NETWORK_SECURITY_ANALYSIS_POLICY_TYPE_NOT_ENABLED",
    "NETWORK_SECURITY_ANALYSIS_POLICY_MANAGEMENT_NOT_DELEGATED",
    "NOT_IN_OWNER_ORGANIZATION",
    "NETWORK_MANAGER_SERVICE_LINKED_ROLE_NOT_ASSUMABLE",
]


# --- restJson1 ser/de ---
def serialize_json(value: ErrorReasonCode) -> str:
    return value


def deserialize_json(data: str) -> ErrorReasonCode:
    return cast(ErrorReasonCode, data)
