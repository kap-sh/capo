"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopeStateReasonCode``."""

from typing import Literal, TypeAlias, cast

NetworkScopeStateReasonCode: TypeAlias = Literal[
    "SCOPE_OWNER_NOT_ORGANIZATION_MEMBER",
    "NETWORK_MANAGER_SERVICE_ACCESS_NOT_ENABLED",
    "SCOPE_OWNER_NOT_NETWORK_MANAGER_DELEGATED_ADMINISTRATOR",
    "NETWORK_SECURITY_ANALYSIS_SERVICE_ACCESS_NOT_ENABLED",
    "NETWORK_SECURITY_ANALYSIS_POLICY_TYPE_NOT_ENABLED",
    "NETWORK_SECURITY_ANALYSIS_POLICY_MANAGEMENT_NOT_DELEGATED",
    "PRINCIPALS_NOT_FULLY_COVERED",
]


# --- restJson1 ser/de ---
def serialize_json(value: NetworkScopeStateReasonCode) -> str:
    return value


def deserialize_json(data: str) -> NetworkScopeStateReasonCode:
    return cast(NetworkScopeStateReasonCode, data)
