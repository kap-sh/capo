"""Generated from Smithy shape ``com.amazonaws.kms#SigningAlgorithmSpec``."""

from typing import Literal, TypeAlias, cast

SigningAlgorithmSpec: TypeAlias = Literal[
    "RSASSA_PSS_SHA_256",
    "RSASSA_PSS_SHA_384",
    "RSASSA_PSS_SHA_512",
    "RSASSA_PKCS1_V1_5_SHA_256",
    "RSASSA_PKCS1_V1_5_SHA_384",
    "RSASSA_PKCS1_V1_5_SHA_512",
    "ECDSA_SHA_256",
    "ECDSA_SHA_384",
    "ECDSA_SHA_512",
    "SM2DSA",
    "ML_DSA_SHAKE_256",
    "ED25519_SHA_512",
    "ED25519_PH_SHA_512",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SigningAlgorithmSpec) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SigningAlgorithmSpec:
    return cast(SigningAlgorithmSpec, data)
