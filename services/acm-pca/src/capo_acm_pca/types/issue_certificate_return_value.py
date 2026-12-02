"""Generated from Smithy shape ``com.amazonaws.acmpca#IssueCertificateReturnValue``."""

from typing import Literal, TypeAlias, cast

IssueCertificateReturnValue: TypeAlias = Literal[
    "ARN",
    "CERTIFICATE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: IssueCertificateReturnValue) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> IssueCertificateReturnValue:
    return cast(IssueCertificateReturnValue, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: IssueCertificateReturnValue) -> str:
    return value


def deserialize_cbor(data: str) -> IssueCertificateReturnValue:
    return cast(IssueCertificateReturnValue, data)
