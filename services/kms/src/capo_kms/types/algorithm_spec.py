"""Generated from Smithy shape ``com.amazonaws.kms#AlgorithmSpec``."""

from typing import Literal, TypeAlias

AlgorithmSpec: TypeAlias = Literal[
    "RSAES_PKCS1_V1_5",
    "RSAES_OAEP_SHA_1",
    "RSAES_OAEP_SHA_256",
    "RSA_AES_KEY_WRAP_SHA_1",
    "RSA_AES_KEY_WRAP_SHA_256",
    "SM2PKE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AlgorithmSpec) -> str:
    return value
