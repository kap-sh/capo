"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyAlgorithm``."""

from typing import Literal, TypeAlias, cast

KeyAlgorithm: TypeAlias = Literal[
    "TDES_2KEY",
    "TDES_3KEY",
    "AES_128",
    "AES_192",
    "AES_256",
    "HMAC_SHA256",
    "HMAC_SHA384",
    "HMAC_SHA512",
    "HMAC_SHA224",
    "RSA_2048",
    "RSA_3072",
    "RSA_4096",
    "ECC_NIST_P256",
    "ECC_NIST_P384",
    "ECC_NIST_P521",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KeyAlgorithm) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> KeyAlgorithm:
    return cast(KeyAlgorithm, data)
