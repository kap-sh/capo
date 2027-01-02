"""Generated from Smithy shape ``com.amazonaws.acmpca#CertificateAuthorityType``."""

from typing import Literal, TypeAlias, cast

CertificateAuthorityType: TypeAlias = Literal[
    "ROOT",
    "SUBORDINATE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateAuthorityType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CertificateAuthorityType:
    return cast(CertificateAuthorityType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CertificateAuthorityType) -> str:
    return value


def _deserialize_cbor(data: str) -> CertificateAuthorityType:
    return cast(CertificateAuthorityType, data)
