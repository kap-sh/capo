"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#OrganizationCredentialType``."""

from typing import Literal, TypeAlias

"""Selects which member-account credential GetSpaceCredentialsForOrganization returns."""
OrganizationCredentialType: TypeAlias = Literal[
    "SPACE_OPERATION",
    "PROVISIONING",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationCredentialType) -> str:
    return value
