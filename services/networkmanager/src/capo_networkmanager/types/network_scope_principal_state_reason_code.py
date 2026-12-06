"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopePrincipalStateReasonCode``."""

from typing import Literal, TypeAlias, cast

NetworkScopePrincipalStateReasonCode: TypeAlias = Literal[
    "ORGANIZATION_ACCESS_LOST",
    "SCOPE_OWNER_NOT_ORGANIZATION_MEMBER",
    "NETWORK_MANAGER_SERVICE_ACCESS_NOT_ENABLED",
    "SCOPE_OWNER_NOT_NETWORK_MANAGER_DELEGATED_ADMINISTRATOR",
    "NOT_IN_OWNER_ORGANIZATION",
    "ORGANIZATIONAL_UNIT_DELETED",
    "NETWORK_MANAGER_SERVICE_LINKED_ROLE_NOT_ASSUMABLE",
    "REGION_NOT_ENABLED",
    "NETWORK_SECURITY_ANALYSIS_POLICY_MANAGEMENT_NOT_DELEGATED",
    "NETWORK_SECURITY_ANALYSIS_POLICY_ATTACHMENT_LIMIT_EXCEEDED",
]


# --- restJson1 ser/de ---
def serialize_json(value: NetworkScopePrincipalStateReasonCode) -> str:
    return value


def deserialize_json(data: str) -> NetworkScopePrincipalStateReasonCode:
    return cast(NetworkScopePrincipalStateReasonCode, data)
