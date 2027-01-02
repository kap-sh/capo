"""Generated from Smithy shape ``com.amazonaws.workspaces#DeletableCertificateBasedAuthProperty``."""

from typing import Literal, TypeAlias

DeletableCertificateBasedAuthProperty: TypeAlias = Literal[
    "CERTIFICATE_BASED_AUTH_PROPERTIES_CERTIFICATE_AUTHORITY_ARN",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeletableCertificateBasedAuthProperty) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeletableCertificateBasedAuthProperty) -> str:
    return value
