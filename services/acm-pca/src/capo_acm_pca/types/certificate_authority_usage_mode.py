"""Generated from Smithy shape ``com.amazonaws.acmpca#CertificateAuthorityUsageMode``."""

from typing import Literal, TypeAlias, cast

CertificateAuthorityUsageMode: TypeAlias = Literal[
    "GENERAL_PURPOSE",
    "SHORT_LIVED_CERTIFICATE",
    "SERVICE_AFFILIATED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateAuthorityUsageMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CertificateAuthorityUsageMode:
    return cast(CertificateAuthorityUsageMode, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CertificateAuthorityUsageMode) -> str:
    return value


def _deserialize_cbor(data: str) -> CertificateAuthorityUsageMode:
    return cast(CertificateAuthorityUsageMode, data)
