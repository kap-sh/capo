"""Generated from Smithy shape ``com.amazonaws.directoryservice#CertificateType``."""

from typing import Literal, TypeAlias, cast

CertificateType: TypeAlias = Literal[
    "ClientCertAuth",
    "ClientLDAPS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CertificateType:
    return cast(CertificateType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CertificateType) -> str:
    return value


def _deserialize_cbor(data: str) -> CertificateType:
    return cast(CertificateType, data)
