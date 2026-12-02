"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DomainAssociationStatus``."""

from typing import Literal, TypeAlias, cast

DomainAssociationStatus: TypeAlias = Literal[
    "CREATING",
    "PENDING_CERTIFICATE_VALIDATION",
    "PENDING_OWNERSHIP_VALIDATION",
    "PENDING_DNS_VALIDATION",
    "PENDING_NS_DELEGATION",
    "PROVISIONING",
    "ACTIVE",
    "UPDATING",
    "DELETING",
    "CREATE_FAILED",
    "UPDATE_FAILED",
    "DELETE_FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DomainAssociationStatus) -> str:
    return value


def deserialize_json(data: str) -> DomainAssociationStatus:
    return cast(DomainAssociationStatus, data)
